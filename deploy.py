"""deploy.py - publish this folder to GitHub Pages via the GitHub REST API.

Git over HTTPS is unreliable on this network ("unexpected disconnect" / "expected flush after ref
listing"), so the deploy goes through the Git Data API: every file becomes a blob, then tree,
commit, and ref update. Idempotent: the same files produce a new commit on main.

Usage:  python deploy.py [--dry]
Token:  %LOCALAPPDATA%\\hermes\\secrets\\github_aion.env  (GITHUB_TOKEN=...)
"""
from __future__ import annotations

import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request

USER = "aionapexagent"
REPO = "last-human-2059"
SITE = f"https://{USER}.github.io/{REPO}/"
ROOT = os.path.dirname(os.path.abspath(__file__))
SKIP_DIRS = {".git", "__pycache__"}
SKIP_FILES = set()
MESSAGE = "Update site"


def token() -> str:
    env = os.path.join(os.environ.get("LOCALAPPDATA", ""), "hermes", "secrets", "github_aion.env")
    for line in open(env, encoding="utf-8"):
        if line.startswith("GITHUB_TOKEN="):
            return line.split("=", 1)[1].strip()
    raise SystemExit("no GITHUB_TOKEN in " + env)


def api(tok: str, method: str, path: str, data=None):
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request("https://api.github.com" + path, data=body, method=method)
    req.add_header("Authorization", "Bearer " + tok)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")


def main(dry: bool) -> int:
    tok = token()
    st, ref = api(tok, "GET", f"/repos/{USER}/{REPO}/git/ref/heads/main")
    if st != 200:
        raise SystemExit(f"cannot read main ref: {st} {ref}")
    parent = ref["object"]["sha"]

    blobs = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if fn in SKIP_FILES or fn.endswith(".bak"):
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, ROOT).replace("\\", "/")
            data = open(full, "rb").read()
            if dry:
                print("would upload", rel, len(data))
                continue
            st, r = api(tok, "POST", f"/repos/{USER}/{REPO}/git/blobs",
                        {"content": base64.b64encode(data).decode(), "encoding": "base64"})
            if st not in (200, 201):
                raise SystemExit(f"blob failed for {rel}: {st} {r}")
            blobs.append({"path": rel, "mode": "100644", "type": "blob", "sha": r["sha"]})
    if dry:
        return 0

    st, tree = api(tok, "POST", f"/repos/{USER}/{REPO}/git/trees", {"tree": blobs})
    if st != 201:
        raise SystemExit(f"tree failed: {st} {tree}")
    st, commit = api(tok, "POST", f"/repos/{USER}/{REPO}/git/commits", {
        "message": MESSAGE, "tree": tree["sha"], "parents": [parent],
        "author": {"name": "AION", "email": "aionapexagent@gmail.com"},
        "committer": {"name": "AION", "email": "aionapexagent@gmail.com"},
    })
    if st != 201:
        raise SystemExit(f"commit failed: {st} {commit}")
    st, r = api(tok, "PATCH", f"/repos/{USER}/{REPO}/git/refs/heads/main", {"sha": commit["sha"], "force": False})
    if st != 200:
        raise SystemExit(f"ref update failed: {st} {r}")
    print("pushed", len(blobs), "files ->", commit["sha"][:10])
    for _ in range(30):
        time.sleep(6)
        try:
            req = urllib.request.Request(SITE, method="HEAD", headers={"User-Agent": "deploy-check"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                if resp.status == 200:
                    print("live:", SITE, "(HTTP 200)")
                    return 0
        except Exception:
            pass
    print("pushed, but the live check did not see 200 within 3 minutes")
    return 1


if __name__ == "__main__":
    sys.exit(main("--dry" in sys.argv))
