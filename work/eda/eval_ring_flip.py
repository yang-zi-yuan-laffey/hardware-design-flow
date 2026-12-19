import json, math
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump7.json",encoding="utf-8-sig"))
S=39.37
pads=[]
for c in j["components"]:
    for p in c["pads"]:
        pads.append([c["designator"], p.get("net",""), p["x"]/S, -p["y"]/S, p.get("width",0)/S, p.get("height",0)/S])
sp=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A2_pads.json"))
nets={"SPK_A":"SPK_A","SPK_B":"SPK_B","VBAT":"VBAT","J2GND":"GND","V5":"V5","FAN_M":"FAN_M","TACH":"","J4GND":"GND","SWIO":"SWIO_DBG","TX":"UART_TX","RX":"UART_RX"}
for k,(x,y) in sp.items(): pads.append(["PAD:"+k, nets[k], x, y, 1.0, 1.0])
def dist(a,b):
    dx=max(0, abs(a[2]-b[2])-(a[4]+b[4])/2); dy=max(0, abs(a[3]-b[3])-(a[5]+b[5])/2)
    return math.hypot(dx,dy)
ring=["C5","C8","R5","R10","C4","C7","R4","C11","R8","C1","C2","C3","C10","R2","R3"]
def nearest(part, flipped=False):
    mine=[p for p in pads if p[0]==part]
    others=[p for p in pads if p[0]!=part]
    if flipped:
        # rotate own pads 180 around part center
        cs=[c for c in j["components"] if c["designator"]==part][0]
        cx,cy=cs["x"]/S,-cs["y"]/S
        mine=[[p[0],p[1],2*cx-p[2],2*cy-p[3],p[4],p[5]] for p in mine]
    best=min(((dist(a,b),a,b) for a in mine for b in others), key=lambda t:t[0])
    dd,a,b=best
    same=(a[1]==b[1] and a[1]!="")
    return dd,a[1],b[0],b[1],same
for d in ring:
    n0=nearest(d,False); n1=nearest(d,True)
    print("%-4s now %.2f %s<>%s.%s %s | flipped %.2f %s<>%s.%s %s" % (d, n0[0], n0[1], n0[2], n0[3], "SAME" if n0[4] else "DIFF", n1[0], n1[1], n1[2], n1[3], "SAME" if n1[4] else "DIFF"))
