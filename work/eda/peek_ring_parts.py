import json
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump.json",encoding="utf-8-sig"))
cs={c["designator"]:c for c in j["components"]}
for d in ["C4","C7","R4","C5","C8","R5","R8","R10","C11","C6","R6","R7"]:
    c=cs[d]
    print(d, "rot",c.get("rotation"), "xy",c["x"],c["y"])
    for p in c.get("pads",[]):
        print("   ", p.get("padNumber"), p.get("net"), round(p["x"]-c["x"],1), round(p["y"]-c["y"],1), p.get("width"), p.get("height"), p.get("shape"))
