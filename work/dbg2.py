import json, pathlib
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
net_by_wire={}; segs=[]
for ln in lines:
    if ln.startswith('{"type":"LINE"'):
        b=ln.split("||",1)[1].rstrip("|")
        if not b.strip(): continue
        o=json.loads(b); segs.append(o)
    if ln.startswith('{"type":"ATTR"'):
        b=ln.split("||",1)[1].rstrip("|")
        if not b.strip(): continue
        o=json.loads(b)
        if o.get("key")=="NET" and o.get("value") and o.get("parentId"): net_by_wire[o["parentId"]]=o["value"]
print("总线段:", len(segs), "NET 标签数:", len(net_by_wire))
hits=[]
for s in segs:
    for (x,y) in ((s.get("startX"),s.get("startY")),(s.get("endX"),s.get("endY"))):
        if x is None: continue
        if round(float(x),2) in (80.0,120.0,160.0,200.0) and round(float(y),2)==330.0:
            hits.append((s.get("lineGroup"), s.get("startX"), s.get("startY"), s.get("endX"), s.get("endY"), net_by_wire.get(s.get("lineGroup"))))
for h in hits: print(h)
