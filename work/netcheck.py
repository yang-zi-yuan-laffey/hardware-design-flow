import json, pathlib, collections

base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()

net_by_wire = {}
segs = []
for ln in lines:
    if ln.startswith('{"type":"WIRE"'):
        body = ln.split("||",1)[1].rstrip("|")
        if not body.strip(): continue
        try: o = json.loads(body)
        except Exception: continue
        wid = o.get("id") or json.loads(ln.split("||",1)[0]).get("id")
    if ln.startswith('{"type":"LINE"'):
        body = ln.split("||",1)[1].rstrip("|")
        if not body.strip(): continue
        try: o = json.loads(body)
        except Exception: continue
        segs.append((o.get("lineGroup"), o.get("startX"), o.get("startY"), o.get("endX"), o.get("endY")))
    if ln.startswith('{"type":"ATTR"'):
        body = ln.split("||",1)[1].rstrip("|")
        if not body.strip(): continue
        try: o = json.loads(body)
        except Exception: continue
        if o.get("key") == "NET" and o.get("value") and o.get("parentId"):
            net_by_wire[o["parentId"]] = o["value"]

# 端点 -> 网络
pt2net = {}
for wid, x1, y1, x2, y2 in segs:
    net = net_by_wire.get(wid)
    if not net: continue
    for (x, y) in ((x1, y1), (x2, y2)):
        if x is None: continue
        pt2net[(round(float(x),2), round(float(y),2))] = net

pins = json.loads((base/"pins4.json").read_text(encoding="utf-8-sig"))
if not isinstance(pins, list): pins = pins["value"]
by_des = {x["d"]: x for x in pins}

actual = collections.defaultdict(list)
floating = []
for d, info in by_des.items():
    for pin in info["pins"]:
        key = (round(float(pin["x"]),2), round(float(pin["y"]),2))
        net = pt2net.get(key)
        if net: actual[net].append(f"{d}.{pin['n']}")
        else: floating.append(f"{d}.{pin['n']}")

print("=== 实际网表（按网络） ===")
for k in sorted(actual): print(f"  {k:<10} {len(actual[k]):2d}  {sorted(actual[k])}")
print("\n未接网络的引脚数:", len(floating))
print("未接列表:", sorted(floating))
