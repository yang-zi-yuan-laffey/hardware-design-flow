import json, pathlib, collections
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board")
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
net_by_wire = {}; segs = []
for ln in lines:
    if ln.startswith('{"type":"LINE"'):
        body = ln.split("||",1)[1].rstrip("|")
        if not body.strip(): continue
        o = json.loads(body); segs.append((o.get("lineGroup"), o.get("startX"), o.get("startY"), o.get("endX"), o.get("endY")))
    if ln.startswith('{"type":"ATTR"'):
        body = ln.split("||",1)[1].rstrip("|")
        if not body.strip(): continue
        o = json.loads(body)
        if o.get("key") == "NET" and o.get("value") and o.get("parentId"):
            net_by_wire[o["parentId"]] = o["value"]
pt2net = {}
for wid, x1, y1, x2, y2 in segs:
    net = net_by_wire.get(wid)
    if not net: continue
    for (x,y) in ((x1,y1),(x2,y2)):
        if x is None: continue
        pt2net[(round(float(x),2), round(float(y),2))] = net
pins = json.loads((base/"work/eda/pins4.json").read_text(encoding="utf-8-sig"))
if not isinstance(pins, list): pins = pins["value"]
actual = collections.defaultdict(list)
for info in pins:
    for pin in info["pins"]:
        k = (round(float(pin["x"]),2), round(float(pin["y"]),2))
        n = pt2net.get(k)
        if n: actual[n].append(f"{info['d']}.{pin['n']}")
out = ["# 实际网表（从原理图文件反解）", "", "| 网络 | 连接点 |", "|---|---|"]
for k in sorted(actual):
    out.append(f"| **{k}** | {', '.join(sorted(actual[k]))} |")
pathlib.Path(base/"work/实际网表.md").write_text("\n".join(out)+"\n", encoding="utf-8")
print("网络数:", len(actual), "连接点:", sum(len(v) for v in actual.values()))
