import json, math
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump8.json",encoding="utf-8-sig"))
S=39.37
for d in ["C5","C8","R5","C11","R8","C1"]:
    c=[x for x in j["components"] if x["designator"]==d][0]
    print(d,"rot",round(c.get("rotation",0),1),"pads:",[(p["padNumber"],p["net"],round(p["x"]/S,2),round(-p["y"]/S,2)) for p in c["pads"]])
