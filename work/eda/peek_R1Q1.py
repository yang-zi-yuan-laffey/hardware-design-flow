import json, math
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump4.json",encoding="utf-8-sig"))
S=39.37
cs=j["components"]
for d in ["R1","Q1"]:
    c=[x for x in cs if x["designator"]==d][0]
    print(d,"at",round(c["x"]/S,2),round(-c["y"]/S,2),"rot",c.get("rotation"))
    for p in c["pads"]:
        print("   pad",p["padNumber"],p["net"],round(p["x"]/S,2),round(-p["y"]/S,2), "w",round(p.get("width",0)/S,2),"h",round(p.get("height",0)/S,2))
