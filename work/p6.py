import json, pathlib
d = json.loads(pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda\pins5.json").read_text(encoding="utf-8-sig"))
lst = d if isinstance(d, list) else d["value"]
for x in lst:
    if x["d"].startswith("J"):
        print(x["d"], [(p["n"], p["nm"]) for p in sorted(x["pins"], key=lambda q: q["n"])])
