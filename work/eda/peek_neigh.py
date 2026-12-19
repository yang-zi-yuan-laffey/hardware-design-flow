import json
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump4.json",encoding="utf-8-sig"))
S=39.37
for d in ["C9","R9","R1","C2","C1","C11","R8","R3","R4","C7"]:
    c=[x for x in j["components"] if x["designator"]==d][0]
    print(d,"at",round(c["x"]/S,2),round(-c["y"]/S,2),"rot",round(c.get("rotation",0),1),"pads:", [(p["padNumber"],p["net"],round(p["x"]/S,2),round(-p["y"]/S,2)) for p in c["pads"]])
