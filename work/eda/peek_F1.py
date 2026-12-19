import json
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump2.json",encoding="utf-8-sig"))
for c in j["components"]:
    if c["designator"]=="F1":
        print("F1", c["x"], c["y"], c.get("rotation"))
        for p in c.get("pads",[]): print("  ",p.get("padNumber"),p.get("net"),round(p["x"]-c["x"],1),round(p["y"]-c["y"],1),p.get("width"),p.get("height"))
