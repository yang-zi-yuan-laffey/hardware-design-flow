import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
pins = json.loads((base/"pins8.json").read_text(encoding="utf-8-sig"))
lst = pins if isinstance(pins, list) else pins["value"]
for x in lst:
    if x["d"] in ("C10","C11"):
        print(x["d"], "位置:", x["x"], x["y"], "引脚:", [(p["n"],p["x"],p["y"]) for p in x["pins"]])
wires = json.loads((base/"wires8.json").read_text(encoding="utf-8"))
print("wires8 中 C10/C11:")
for w in wires:
    if w["des"] in ("C10","C11"):
        print("  ", w)
