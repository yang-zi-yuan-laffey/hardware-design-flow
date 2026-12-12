import pathlib, json, collections
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board")

# 网表同步
p = base/"网表.md"; s = p.read_text(encoding="utf-8")
s = s.replace("| **VBAT** | F1.1, J2.1, J4.1 | 电池正极；J4-1 为调试供电入口 |",
              "| **VBAT** | F1.1, J2.1 | 电池正极（J4-1 已断开，防调试电源倒灌电池） |")
s = s.replace("| J4 | XH2.54-5P | 1–5 | VBAT / GND / SWIO / TX / RX（调试） |",
              "| J4 | XH2.54-5P | 1=空 / 2–5 | 2=GND, 3=SWIO, 4=TX, 5=RX；**第 1 脚不接**，调试供电请接 J2 |")
s = s.replace("> 连接器的固定脚（J1/J2 的 3、4；J3 的 4、5）不接网络。",
              "> 连接器的固定脚（J1/J2 的 3、4；J3 的 4、5）不接网络。\n> **J4.1 刻意不接**：原设计直接并在 VBAT，调试时 5 V 会倒灌电池，已断开。调试供电改从 J2 接入。")
s = s.replace("| J1.3/4、J2.3/4、J3.4/5 | 连接器固定脚 |",
              "| J1.3/4、J2.3/4、J3.4/5 | 连接器固定脚 |\n| J4.1 | 刻意断开，避免调试电源倒灌电池 |")
s = s.replace("**共 20 个网络、81 个连接点。**", "**共 20 个网络、80 个连接点。**")
s = s.replace("| 2026-12-12 | 补 J1–J4；D1 由 BAT54（1=A/2=NC/3=K，误接 NC）改为 B5819W（1=K/2=A）；C9 由 10 µF 改 100 nF；U1.21 EP 接地 |",
              "| 2026-12-12 | 补 J1–J4；D1 由 BAT54（1=A/2=NC/3=K，误接 NC）改为 B5819W（1=K/2=A）；C9 由 10 µF 改 100 nF；U1.21 EP 接地；**J4.1 断开**（防倒灌） |")
p.write_text(s, encoding="utf-8")

# 重新生成实际网表
p2 = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p2.read_text(encoding="utf-8", errors="replace").splitlines()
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
d=json.loads((base/"work/eda/pins6.json").read_text(encoding="utf-8-sig"))
lst=d if isinstance(d,list) else d["value"]
actual=collections.defaultdict(list)
for info in lst:
    for pin in info["pins"]:
        k=(round(float(pin["x"]),2),round(float(pin["y"]),2))
        n=pt2net.get(k)
        if n: actual[n].append(f"{info['d']}.{pin['n']}")
out=["# 实际网表（从原理图文件反解）","","| 网络 | 连接点 |","|---|---|"]
for k in sorted(actual):
    out.append(f"| **{k}** | {', '.join(sorted(actual[k]))} |")
out.append("")
out.append(f"共 {len(actual)} 个网络、{sum(len(v) for v in actual.values())} 个连接点。")
(base/"work/实际网表.md").write_text("\n".join(out)+"\n", encoding="utf-8")
print("网络数:", len(actual), "连接点:", sum(len(v) for v in actual.values()))
