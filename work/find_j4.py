import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
d = json.loads((base/"pins6.json").read_text(encoding="utf-8-sig"))
lst = d if isinstance(d, list) else d["value"]
j4 = next(x for x in lst if x["d"]=="J4")
p1 = next(p for p in j4["pins"] if p["n"]=="1")
print("J4.1 坐标:", p1["x"], p1["y"])

# 在 esch2 里找端点落在该点的 LINE，取其 lineGroup
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
target = None
for ln in lines:
    if not ln.startswith('{"type":"LINE"'): continue
    b = ln.split("||",1)[1].rstrip("|")
    if not b.strip(): continue
    o = json.loads(b)
    for (x,y) in ((o.get("startX"),o.get("startY")),(o.get("endX"),o.get("endY"))):
        if x is None: continue
        if round(float(x),2)==round(float(p1["x"]),2) and round(float(y),2)==round(float(p1["y"]),2):
            target = o.get("lineGroup"); break
    if target: break
print("对应 wire 组:", target)
(base/"j4_wire.json").write_text(json.dumps({"wireId": target}, ensure_ascii=False), encoding="utf-8")
