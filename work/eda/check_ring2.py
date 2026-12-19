import json
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump.json",encoding="utf-8-sig"))
cs={c["designator"]:c for c in j["components"]}
S=39.3701
ring={
 "R10":(13.4,8.8,0),"C4":(13.4,10.0,180),"C7":(13.4,11.2,0),"R4":(13.4,12.4,0),
 "C5":(8.6,6.4,90),"C8":(10.4,6.4,-90),"R5":(12.2,6.4,-90),
 "C11":(9.2,13.6,90),"R8":(10.8,13.6,90),
 "R6":(6.6,8.8,0),"R7":(6.6,10.0,180),"C6":(6.6,11.2,180),
}
def half(d):
    c=cs[d]; xs=[abs(p["x"]-c["x"])+p["width"]/2 for p in c["pads"]]; ys=[abs(p["y"]-c["y"])+p["height"]/2 for p in c["pads"]]
    return max(xs),max(ys)
for d,(x,y,r) in ring.items():
    hx,hy=half(d)
    if abs(r)==90: hx,hy=hy,hx
    bx0=x*S-hx; bx2=x*S+hx; byc=-y*S; by1=byc+hy; by0=byc-hy
    for o,oc in cs.items():
        if o in ring: continue
        ob=oc["bbox"]
        if bx0<ob["maxX"] and ob["minX"]<bx2 and by0<ob["maxY"] and ob["minY"]<by1:
            print("conflict",d,"×",o)
