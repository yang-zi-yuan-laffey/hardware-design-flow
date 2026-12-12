import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
pins = json.loads((base/"pins8.json").read_text(encoding="utf-8-sig"))
lst = pins if isinstance(pins, list) else pins["value"]
u1 = next(x for x in lst if x["d"]=="U1")
print("U1 位置:", u1["x"], u1["y"])
ps = sorted([(p["n"], p["x"], p["y"]) for p in u1["pins"]], key=lambda t: (-t[2], t[1]))
for n,x,y in ps: print(f"  pin{n:<3} ({x},{y})")
wires = json.loads((base/"wires8.json").read_text(encoding="utf-8"))
print("wires8 中 U1:")
for w in wires:
    if w["des"]=="U1": print(f"  pin{w['pin']:<3} net={w['net']:<9} ({w['x1']},{w['y1']})->({w['x2']},{w['y2']})")
