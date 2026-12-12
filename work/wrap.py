import pathlib
root = pathlib.Path(r"D:\大肥鱼工作区\circuit")
p = root/"错题本.md"; s = p.read_text(encoding="utf-8")
s += """
## E-014 · 引线互相重叠造成短路，而检查只看"网络数量"

- **错在哪**：给 MCU 做标签错开时用了最长 320 单位的长引线，而 U1 和其他器件共用同一行，长引线横穿整行，与 C10/C11 的引线在同一 y 上重叠——这是真实的电气短路
- **为什么没发现**：我的检查器只做"引脚→网络"的点匹配，不做"线段几何重叠"检查；两条线重叠时，端点各自匹配正确，只是中间连成了一体
- **连带现象**：C10.2 的标签被吸附到重叠线段的端点，值取成了 V5
- **怎么防**：①新增**同类线段重叠检测**（同 y 的水平线、同 x 的垂直线，区间相交即报错）②布局上让需要长引线的器件独占一行
"""
p.write_text(s, encoding="utf-8")

# 更新实际网表
import json, collections
base = root/"fan-board"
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
d=json.loads((base/"work/eda/pins9.json").read_text(encoding="utf-8-sig"))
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
print("ok")
