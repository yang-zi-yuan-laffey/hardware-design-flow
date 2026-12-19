import json
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump.json",encoding="utf-8-sig"))
cs=j["components"]
for c in cs:
    if c["designator"]=="U1":
        print("U1", c["x"], c["y"], c.get("rotation"))
        for p in c.get("pads",[]):
            print("  ", p.get("padNumber"), p.get("net"), round(p["x"]-c["x"],1), round(p["y"]-c["y"],1), p.get("width"), p.get("height"))
        break
