import json
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump2.json",encoding="utf-8-sig"))
cs={c["designator"]:c for c in j["components"]}
for d in ["C1","C2","C3","C10","R2","R3","Q1","Q2"]:
    c=cs[d]
    print(d,"rot",c.get("rotation"),"w/h",c.get("bbox"))
    for p in c.get("pads",[])[:6]:
        print("   ",p.get("padNumber"),p.get("net"),round(p["x"]-c["x"],1),round(p["y"]-c["y"],1))
