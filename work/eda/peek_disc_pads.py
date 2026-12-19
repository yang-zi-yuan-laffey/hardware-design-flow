import json
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump4.json",encoding="utf-8-sig"))
S=39.37
for c in j["components"]:
    if c["designator"] in ("Q2","D1","D2","F1"):
        print(c["designator"], "at",round(c["x"]/S,2),round(-c["y"]/S,2),"rot",round(c.get("rotation",0),1))
        for p in c["pads"]:
            print("   ",p["padNumber"],p["net"],"@",round(p["x"]/S,2),round(-p["y"]/S,2),"w",round(p.get("width",0)/S,2),"h",round(p.get("height",0)/S,2))
