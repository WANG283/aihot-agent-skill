#!/usr/bin/env python3
"""AIHOT 公开只读接口的轻量客户端（匿名，无需 API Key）。"""
import sys, json, urllib.request

BASE = "https://aihot.news/api"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "aihot-agent-skill/0.1"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))

def main(argv):
    cmd = argv[1] if len(argv) > 1 else "today"
    if cmd == "today":
        data = get("/digest/today")
    elif cmd == "search" and len(argv) > 2:
        from urllib.parse import quote
        data = get("/search?q=" + quote(argv[2]))
    elif cmd == "ranking":
        data = get("/ranking/models")
    else:
        print(__doc__); return 1
    print(json.dumps(data, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
