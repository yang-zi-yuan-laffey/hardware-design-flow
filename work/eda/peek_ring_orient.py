import json
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump5.json",encoding="utf-8-sig"))
S=39.37
ring=["C5","C8","R5","R10","C4","C7","R4","C11","R8"]
for d in ring:
    c=[x for x in j["components"] if x["designator"]==d][0]
    print(d,"at",round(c["x"]/S,2),round(-c["y"]/S,2),"rot",round(c.get("rotation",0),1),[(p["padNumber"],p["net"],round(p["x"]/S,2),round(-p["y"]/S,2)) for p in c["pads"]])
