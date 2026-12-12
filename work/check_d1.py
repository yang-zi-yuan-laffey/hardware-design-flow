import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
pins = json.loads((base/"pins4.json").read_text(encoding="utf-8-sig"))
if not isinstance(pins, list): pins = pins["value"]
for d in ("D1","D2","U1","C9"):
    info = next(x for x in pins if x["d"]==d)
    ps = sorted([(p["n"], p["nm"], p["x"], p["y"]) for p in info["pins"]], key=lambda t: t[0])
    print(d, "->", [(n, nm) for n,nm,_,_ in ps][:8], "共", len(ps), "脚")
