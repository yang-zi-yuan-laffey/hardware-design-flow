import json, pathlib
d = json.loads(pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda\pins5.json").read_text(encoding="utf-8-sig"))
lst = d if isinstance(d, list) else d["value"]
for x in lst:
    if x["d"].startswith("J") or x["d"] in ("D1","C9","U1"):
        ps = sorted([p["n"] for p in x["pins"]])
        print(x["d"], "pin数:", len(ps), ps[:8])
