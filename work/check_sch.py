import json, pathlib, collections, re
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic1\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
types = collections.Counter()
nets = collections.Counter()
comps = []
for ln in lines:
    m = re.match(r'^\{"type":"([A-Z_]+)"', ln)
    if not m: continue
    t = m.group(1); types[t] += 1
    if t == "WIRE":
        # 第二段 JSON 里找 net
        parts = ln.split("||")
        if len(parts) >= 2:
            body = parts[1].rstrip("|")
            try:
                o = json.loads(body)
                n = o.get("net") or o.get("netName") or ""
                if n: nets[n] += 1
            except Exception:
                pass
    if t == "COMPONENT":
        parts = ln.split("||")
        if len(parts) >= 2:
            try:
                o = json.loads(parts[1].rstrip("|"))
                comps.append(o.get("designator") or o.get("id"))
            except Exception:
                pass
print("记录类型:", dict(types))
print("COMPONENT 数:", types.get("COMPONENT", 0))
print("WIRE 数:", types.get("WIRE", 0))
print("网络数:", len(nets))
for k, v in sorted(nets.items()):
    print(f"  {k}: {v} 段")
