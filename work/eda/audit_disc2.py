import json, math
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump5.json",encoding="utf-8-sig"))
S=39.37
for d in ["R1","F1","C9","D1"]:
    c=[x for x in j["components"] if x["designator"]==d][0]
    print(d,"at",round(c["x"]/S,2),round(-c["y"]/S,2),"rot",round(c.get("rotation",0),1),"pads:",[(p["padNumber"],p["net"],round(p["x"]/S,2),round(-p["y"]/S,2)) for p in c["pads"]])
pads=[]
for c in j["components"]:
    for p in c["pads"]:
        pads.append((c["designator"], p.get("net",""), p["x"]/S, -p["y"]/S, p.get("width",0)/S, p.get("height",0)/S))
def dist(a,b):
    dx=max(0, abs(a[2]-b[2])-(a[4]+b[4])/2); dy=max(0, abs(a[3]-b[3])-(a[5]+b[5])/2)
    return math.hypot(dx,dy)
for d in ["Q1","Q2","D1","D2","F1"]:
    mine=[p for p in pads if p[0]==d]; others=[p for p in pads if p[0]!=d]
    pairs=sorted((dist(a,b),a,b) for a in mine for b in others)
    print("=== ",d)
    for dd,a,b in pairs[:5]:
        same=(a[1]==b[1] and a[1]!="")
        print("   %.2f  %s(%s) <-> %s(%s) %s" % (dd, a[0], a[1], b[0], b[1], "SAME" if same else "DIFF"))
