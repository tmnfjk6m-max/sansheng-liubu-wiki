import sys, json, urllib.parse
from scrapling.fetchers import Fetcher

def q(params):
    url = "https://zh.wikisource.org/w/api.php?" + urllib.parse.urlencode(params)
    r = Fetcher.get(url, timeout=30, stealthy_headers=True, impersonate="chrome")
    return json.loads(r.body.decode("utf-8", "ignore"))

for prefix in sys.argv[1:]:
    data = q({"action": "query", "list": "allpages", "apprefix": prefix,
              "aplimit": "40", "format": "json"})
    pages = data.get("query", {}).get("allpages", [])
    print(f"## {prefix}: {len(pages)} pages")
    for p in pages:
        print("   ", p["title"])
