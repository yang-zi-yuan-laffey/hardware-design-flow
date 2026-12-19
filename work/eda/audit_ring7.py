import json, math
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump7.json",encoding="utf-8-sig"))
S=39.37
pads=[]
for c in j["components"]:
    for p in c["pads"]:
        pads.append((c["designator"], p.get("net",""), p["x"]/S, -p["y"]/S, p.get("width",0)/S, p.get("height",0)/S))
def dist(a,b):
    dx=max(0, abs(a[2]-b[2])-(a[4]+b[4])/2); dy=max(0, abs(a[3]-b[3])-(a[5]+b[5])/2)
    return math.hypot(dx,dy)
ring=["C5","C8","R5","R10","C4","C7","R4","C11","R8","C1","C2","C3","C10","R2","R3"]
for d in ring:
    mine=[p for p in pads if p[0]==d]; others=[p for p in pads if p[0]!=d]
    pairs=sorted((dist(a,b),a,b) for a in mine for b in others)
    dd,a,b=pairs[0]; same=(a[1]==b[1] and a[1]!="")
    print("%-4s nearest %.2f  %s(%s) <-> %s(%s) %s" % (d, dd, d, a[1], b[0], b[1], "SAME" if same else "DIFF"))
