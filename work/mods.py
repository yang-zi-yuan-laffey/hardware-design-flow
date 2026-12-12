import json, pathlib, collections
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
d = json.loads((base/"pins7.json").read_text(encoding="utf-8-sig"))
lst = d if isinstance(d, list) else d["value"]
for x in lst:
    mods = collections.Counter((p["x"]%10, p["y"]%10) for p in x["pins"])
    flag = "混合" if len(mods) > 1 else ("对齐" if (0,0) in mods else "需移5")
    print(f"{x['d']:<5} 位置=({x['x']},{x['y']}) 余数={dict(mods)} -> {flag}")
