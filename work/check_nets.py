import json, pathlib, collections, re
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic1\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
nets = collections.Counter()
for ln in lines:
    if not ln.startswith('{"type":"ATTR"'): continue
    parts = ln.split("||")
    if len(parts) < 2: continue
    try:
        o = json.loads(parts[1].rstrip("|"))
    except Exception:
        continue
    if o.get("key") == "NET" and o.get("value"):
        nets[o["value"]] += 1
print("网络数:", len(nets))
for k, v in sorted(nets.items()):
    print(f"  {k:<10} {v}")
