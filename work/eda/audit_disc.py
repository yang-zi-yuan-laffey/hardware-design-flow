import json, math
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump4.json",encoding="utf-8-sig"))
S=39.37
pads=[]  # (owner, net, x_mm, y_mm, w, h)
for c in j["components"]:
    for p in c["pads"]:
        pads.append((c["designator"], p.get("net",""), p["x"]/S, -p["y"]/S, p.get("width",0)/S, p.get("height",0)/S))
def dist(a,b):
    dx=max(0, abs(a[2]-b[2])-(a[4]+b[4])/2)
    dy=max(0, abs(a[3]-b[3])-(a[5]+b[5])/2)
    return math.hypot(dx,dy)
disc=["Q1","Q2","D1","D2","F1"]
for d in disc:
    mine=[p for p in pads if p[0]==d]
    others=[p for p in pads if p[0]!=d]
    pairs=[]
    for a in mine:
        for b in others:
            dd=dist(a,b)
            pairs.append((dd,a,b))
    pairs.sort()
    print("=== ",d)
    shown=set()
    for dd,a,b in pairs[:8]:
        same = (a[1]==b[1] and a[1]!="")
        print("   %.2f mm  %s.%s(%s) <-> %s.%s(%s) %s" % (dd, a[0], a[1], a[1], b[0], b[1], b[1], "SAME" if same else ("BOTH-NC" if a[1]=="" and b[1]=="" else "DIFF")))
