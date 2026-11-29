import json, re, sys, time, urllib.parse, pathlib, datetime, concurrent.futures
from scrapling.fetchers import Fetcher
from markdownify import markdownify as md
from bs4 import BeautifulSoup

BASE = pathlib.Path(__file__).resolve().parents[1]
CORPUS = BASE / "corpus"
SEEDS = json.loads((BASE / "scripts" / "seeds.json").read_text(encoding="utf-8"))
MANIFEST = BASE / "manifest.json"

KILL = ("style,script,noscript,sup.reference,.mw-editsection,.navbox,.reflist,.reference,"
        ".mw-references-wrap,.catlinks,.printfooter,.mw-jump-link,.metadata.plainlinks,"
        "table.vertical-navbox,.sistersitebox,.mw-empty-elt,#toc")

def api(site, title):
    host = "zh.wikipedia.org" if site == "wiki" else "zh.wikisource.org"
    if site == "wiki":
        return f"https://{host}/api/rest_v1/page/html/{urllib.parse.quote(title, safe='')}"
    return f"https://{host}/wiki/{urllib.parse.quote(title, safe='/')}"

def clean(html):
    soup = BeautifulSoup(html, "lxml")
    for el in soup.select(KILL):
        el.decompose()
    for el in soup.find_all(string=re.compile(r"^\[?\s*(編輯|编辑)\s*\]?$")):
        el.extract()
    txt = md(str(soup), heading_style="ATX", strip=["a"])
    txt = re.sub(r"\[\s*\d+\s*\]", "", txt)
    txt = re.sub(r"\n{3,}", "\n\n", txt)
    txt = re.sub(r"[ \t]{2,}", " ", txt)
    return txt.strip()

def one(item):
    group, title, site = item
    for attempt in (1, 2):
        try:
            r = Fetcher.get(api(site, title), timeout=40, stealthy_headers=True, impersonate="chrome")
            if r.status != 200:
                raise RuntimeError(f"http{r.status}")
            body = clean(r.body.decode("utf-8", "ignore") if isinstance(r.body, bytes) else str(r.html_content))
            if len(body) < 300:
                raise RuntimeError("too-short")
            safe = re.sub(r"[/\\:*?\"<>|]", "_", title)[:60]
            d = CORPUS / group
            d.mkdir(parents=True, exist_ok=True)
            f = d / f"{safe}.md"
            fm = (f"---\ntitle: {title}\ngroup: {group}\nsite: {site}\n"
                  f"source: {api(site, title)}\nfetched: {datetime.date.today()}\nchars: {len(body)}\n---\n\n")
            f.write_text(fm + f"# {title}\n\n" + body, encoding="utf-8")
            return {"group": group, "title": title, "site": site, "file": str(f.relative_to(BASE)),
                    "chars": len(body), "status": "ok"}
        except Exception as e:
            if attempt == 2:
                return {"group": group, "title": title, "site": site, "status": f"fail:{type(e).__name__}:{e}"}
            time.sleep(1.5)

def main():
    jobs = []
    for g in ("origins", "tang", "transition", "inspiration"):
        for t in SEEDS.get(g, []):
            jobs.append((g, t, "wiki"))
    for t in SEEDS.get("classics", []):
        jobs.append(("classics", t, "source"))
    only = sys.argv[1] if len(sys.argv) > 1 else None
    seeds = SEEDS
    if only and only.startswith("file:"):
        seeds = json.loads(pathlib.Path(only[5:]).read_text(encoding="utf-8"))
        only = None
    jobs = []
    for g in seeds:
        for t in seeds[g]:
            if g in ("origins", "tang", "transition", "inspiration"):
                jobs.append((g, t, "wiki"))
            else:
                jobs.append((g, t, "source"))
    if only:
        jobs = [j for j in jobs if j[0] == only]
    print(f"JOBS {len(jobs)}")
    out, t0 = [], time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for i, res in enumerate(ex.map(one, jobs), 1):
            out.append(res)
            flag = "OK " if res["status"] == "ok" else "FAIL"
            print(f"{i:>3} {flag} {res['group']}/{res['title']} {res.get('chars','')} {'' if res['status']=='ok' else res['status'][:40]}", flush=True)
            time.sleep(0.35)
    old = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else []
    keep = {(r["group"], r["title"]): r for r in old}
    for r in out:
        if r["status"] == "ok":
            keep[(r["group"], r["title"])] = r
    MANIFEST.write_text(json.dumps(list(keep.values()), ensure_ascii=False, indent=1), encoding="utf-8")
    ok = sum(1 for r in out if r["status"] == "ok")
    tot = sum(r.get("chars", 0) for r in out if r["status"] == "ok")
    print(f"DONE ok={ok}/{len(jobs)} chars={tot} secs={int(time.time()-t0)}")

main()
