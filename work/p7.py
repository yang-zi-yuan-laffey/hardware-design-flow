import json, pathlib, collections
d = json.loads(pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda\pins7.json").read_text(encoding="utf-8-sig"))
lst = d if isinstance(d, list) else d["value"]
print("器件数:", len(lst))
mods = collections.Counter()
for x in lst:
    for p in x["pins"]:
        mods[(p["x"] % 10, p["y"] % 10)] += 1
print("引脚坐标 mod 10 分布:", dict(mods))
print("标准化后器件名示例:", [(x["d"], x["name"]) for x in lst[:4]])
