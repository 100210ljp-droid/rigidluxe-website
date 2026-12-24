# -*- coding: utf-8 -*-
import json, pathlib, re, urllib.parse, subprocess, sys
d = json.load(open("_ref_images.json", encoding="utf-8"))
names = sorted({i["src"] for i in d["images"] if i["src"].startswith("http")})
names = [re.sub(r"-\d+x\d+(\.\w+)$", r"\1", u) for u in names]
names = sorted(set(names))
out = pathlib.Path("_ref_dl"); out.mkdir(exist_ok=True)
todo = []
for u in names:
    base = urllib.parse.unquote(u.split("/")[-1])
    safe = re.sub(r"[^A-Za-z0-9._-]", "_", base).lower()
    p = out / safe
    if p.exists() and p.stat().st_size > 1000:
        continue
    todo.append((u, p))
print("todo", len(todo), flush=True)
# parallel downloads with curl
import concurrent.futures as cf
def dl(item):
    u, p = item
    try:
        r = subprocess.run(["curl", "-s", "-L", "--max-time", "40", "-A", "Mozilla/5.0", "-o", str(p), u], capture_output=True, timeout=60)
        if p.exists() and p.stat().st_size > 1000:
            return (u, "ok")
        return (u, "small")
    except Exception as e:
        return (u, str(e)[:60])
ok = fail = 0
with cf.ThreadPoolExecutor(max_workers=12) as ex:
    for u, st in ex.map(dl, todo):
        if st == "ok": ok += 1
        else: fail += 1
print("ok", ok, "fail", fail)
