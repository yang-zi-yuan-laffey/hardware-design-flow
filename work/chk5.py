import json, pathlib, collections
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
des = collections.Counter()
pos = []
for ln in lines:
    if not ln.startswith('{"type":"COMPONENT"'): continue
    try: o = json.loads(ln.split("||",1)[1].rstrip("|"))
    except Exception: continue
    d = o.get("designator") or o.get("id")
    des[d] += 1
    pos.append((d, o.get("x"), o.get("y")))
dup = {k:v for k,v in des.items() if v>1}
print("组件记录:", sum(des.values()), "唯一位号:", len(des))
print("重复位号:", dup)
print("样例前 6:", pos[:6])
