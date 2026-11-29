# -*- coding: utf-8 -*-
import json, base64, subprocess, pathlib, sys

DOC = pathlib.Path("/Users/chenhaowei/DoubaoWork/chats/2026-11-29/new-chat-38/sansheng-liubu-vault/docs_pr/sansheng-liubu-reference.md")
UP = "tmnfjk6m-max"
REPO = "edict"
BRANCH = "docs/sansheng-liubu-reference"

def api(*a, inp=None):
    p = subprocess.run(["gh", "api", *a], capture_output=True, input=inp)
    out = p.stdout.decode("utf-8", "ignore")
    if p.returncode != 0:
        raise RuntimeError(out[:300] + p.stderr.decode()[:200])
    return json.loads(out) if out.strip().startswith(("{", "[")) else out

# 1) fork（已存在則略過）
try:
    api(f"repos/{UP}/{REPO}", "--jq", ".full_name")
    print("fork exists")
except Exception:
    subprocess.run(["gh", "repo", "fork", f"cft0808/{REPO}", "--clone=false"], capture_output=True)
    print("forked")

# 2) 取 fork 預設分支 SHA
info = api(f"repos/{UP}/{REPO}")
base = info["default_branch"]
sha = api(f"repos/{UP}/{REPO}/git/ref/heads/{base}")["object"]["sha"]

# 3) 建分支
try:
    api(f"repos/{UP}/{REPO}/git/refs", "-X", "POST",
        "-f", f"ref=refs/heads/{BRANCH}", "-f", f"sha={sha}")
    print("branch created")
except Exception as e:
    print("branch maybe exists:", str(e)[:80])

# 4) 上傳檔案
content = base64.b64encode(DOC.read_bytes()).decode()
api(f"repos/{UP}/{REPO}/contents/docs/sansheng-liubu-reference.md", "-X", "PUT",
    "-f", "message=docs: 新增三省六部制度参考（角色设计的史料依据）",
    "-f", f"content={content}", "-f", f"branch={BRANCH}")
print("file uploaded")
