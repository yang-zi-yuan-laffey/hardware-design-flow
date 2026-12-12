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
d=json.loads((base/"pins6.json").read_text(encoding="utf-8-sig"))
lst=d if isinstance(d,list) else d["value"]
actual=collections.defaultdict(list); floating=[]
for info in lst:
    for pin in info["pins"]:
        k=(round(float(pin["x"]),2),round(float(pin["y"]),2))
        n=pt2net.get(k)
        if n: actual[n].append(f"{info['d']}.{pin['n']}")
        else: floating.append(f"{info['d']}.{pin['n']}")
print("网络数:", len(actual), "连接点:", sum(len(v) for v in actual.values()))
for k in sorted(actual): print(f"  {k:<10}{len(actual[k]):2d}  {sorted(actual[k])}")
print("悬空:", sorted(floating))
# 完备性检查：所有器件位号是否都在
print("器件数:", len(lst))
