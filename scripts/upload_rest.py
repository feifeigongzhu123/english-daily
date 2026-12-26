#!/usr/bin/env python3
"""Upload changed files to GitHub using Git Data REST API (fallback when GraphQL is blocked)."""
import base64
import json
import sys
import time
from pathlib import Path

import requests

ROOT = Path(r"D:\AI\ZCode\english-daily")
TOKEN_FILE = Path.home() / ".zcode" / "secrets" / "english-daily-token.txt"
OWNER = "feifeigongzhu123"
REPO = "english-daily"
MAIN = "main"
TOKEN = TOKEN_FILE.read_text(encoding="utf-8").strip()

HEADERS = {
    "Authorization": "Bearer " + TOKEN,
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "english-daily-uploader",
}
REST = "https://api.github.com"
EXCLUDE_PARTS = {"jenny", "guy", "sonia"}


def rest(method, path, retries=6, **kwargs):
    for attempt in range(retries):
        try:
            r = requests.request(method, REST + path, headers=HEADERS, timeout=180, **kwargs)
        except requests.RequestException as exc:
            print("net retry", exc, flush=True)
            time.sleep(min(30, 2 ** attempt))
            continue
        if r.status_code in (403, 408, 413, 429, 499, 500, 502, 503, 504, 520):
            wait = min(60, 2 ** attempt)
            print(f"retry {method} {path} in {wait}s ({r.status_code})", flush=True)
            time.sleep(wait)
            continue
        if r.status_code >= 400:
            raise RuntimeError(f"{method} {path} -> {r.status_code}: {r.text[:300]}")
        return r.json()
    raise RuntimeError(f"{method} {path} failed")


def collect():
    out = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        parts = set(rel.parts)
        if ".git" in parts or "__pycache__" in parts or parts.intersection(EXCLUDE_PARTS):
            continue
        if path.name in {"upload_v180.py", "upload_v181.py"} or path.suffix in {".zip", ".log"}:
            continue
        data = path.read_bytes()
        if rel.as_posix() == ".nojekyll" and not data:
            data = b"\n"
        out.append((rel.as_posix(), data))
    return out


def main():
    ref = rest("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/{MAIN}")
    head = ref["object"]["sha"]
    commit = rest("GET", f"/repos/{OWNER}/{REPO}/git/commits/{head}")
    base_tree = commit["tree"]["sha"]
    tree = rest("GET", f"/repos/{OWNER}/{REPO}/git/trees/{base_tree}?recursive=1")
    remote = {e["path"]: e for e in tree.get("tree", []) if e.get("type") == "blob"}

    entries = []
    files = collect()
    for rel, data in files:
        # skip unchanged by comparing size first (cheap), then sha via blob creation is expensive; use local git blob sha
        import hashlib
        sha = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
        if rel in remote and remote[rel].get("sha") == sha:
            continue
        print("uploading", rel, len(data), flush=True)
        blob = rest("POST", f"/repos/{OWNER}/{REPO}/git/blobs", json={
            "content": base64.b64encode(data).decode("ascii"),
            "encoding": "base64",
        })
        entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})
    print("changed files:", len(entries), flush=True)
    if not entries:
        print("NOTHING_TO_UPLOAD", flush=True)
        return
    new_tree = rest("POST", f"/repos/{OWNER}/{REPO}/git/trees", json={
        "base_tree": base_tree,
        "tree": entries,
    })
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    new_commit = rest("POST", f"/repos/{OWNER}/{REPO}/git/commits", json={
        "message": f"v{version}: update",
        "tree": new_tree["sha"],
        "parents": [head],
    })
    rest("PATCH", f"/repos/{OWNER}/{REPO}/git/refs/heads/{MAIN}", json={"sha": new_commit["sha"]})
    print("COMMIT", new_commit["sha"], flush=True)


if __name__ == "__main__":
    main()
