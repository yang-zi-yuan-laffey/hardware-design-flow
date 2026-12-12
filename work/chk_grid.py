import json, pathlib, collections
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
net_by_wire={}; segs=[]
for ln in lines:
    if ln.startswith('{"type":"LINE"'):
        b=ln.split("||",1)[1].rstrip("|")
        if not b.strip(): continue
        o=json.loads(b); segs.append((o.get("lineGroup"),o.get("startX"),o.get("startY"),o.get("endX"),o.get("endY")))
    if ln.startswith('{"type":"ATTR"'):
        b=ln.split("||",1)[1].rstrip("|")
        if not b.strip(): continue
        o=json.loads(b)
        if o.get("key")=="NET" and o.get("value") and o.get("parentId"): net_by_wire[o["parentId"]]=o["value"]
pt2net={}
for wid,x1,y1,x2,y2 in segs:
    n=net_by_wire.get(wid)
    if not n: continue
    for (x,y) in ((x1,y1),(x2,y2)):
        if x is None: continue
        pt2net[(round(float(x),2),round(float(y),2))]=n
# 标签坐标是否都在格点
offgrid = [k for k in pt2net if k[0] % 10 != 0 or k[1] % 10 != 0]
print("线段数:", len(segs), "标签坐标偏离格点:", len(offgrid))
# 用新坐标重新反解：需要重新取引脚
