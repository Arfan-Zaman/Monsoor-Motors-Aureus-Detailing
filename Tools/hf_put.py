#!/opt/miniconda3/bin/python -I
"""Upload local files to Higgsfield when the media_upload result was hidden by context-mode.

Usage: hf_put.py <context-mode source id, e.g. so8> <file> [<file> ...]
Reads the stored media_upload result, PUTs each file to its upload_url in order and prints the media ids
(then call media_confirm with them).
"""
import re, subprocess, sys
from pathlib import Path

SEARCH = sorted(Path.home().glob(".claude/plugins/cache/context-mode/context-mode/*/search.mjs"))[-1]
PROJECT = "/Users/mdarfanuzzaman/Documents/Monsoor Motors PTY LTD"
t = subprocess.run(["node", str(SEARCH), sys.argv[1], "upload_url", PROJECT], capture_output=True, text=True).stdout
t = t.replace("\n", "").replace("\r", "")
urls = [u.replace("\\u0026", "&") for u in re.findall(r'"upload_url":"(https://upload\.higgsfield\.ai/[^"]+)"', t)]
for u, f in zip(urls, sys.argv[2:]):
    ct = "image/png" if f.lower().endswith(".png") else "image/jpeg"
    r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-X", "PUT", "-H", f"Content-Type: {ct}",
                        "-H", "If-None-Match: *", "--data-binary", "@" + f, u], capture_output=True, text=True)
    print(re.search(r"/([0-9a-f-]{36})\.", u).group(1), Path(f).name, r.stdout)
