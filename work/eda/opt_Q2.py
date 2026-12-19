import json, math
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump6.json",encoding="utf-8-sig"))
S=39.37
pads=[]
for c in j["components"]:
    for p in c["pads"]:
        pads.append((c["designator"], p.get("net",""), p["x"]/S, -p["y"]/S, p.get("width",0)/S, p.get("height",0)/S))
sp=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A2_pads.json"))
nets={"SPK_A":"SPK_A","SPK_B":"SPK_B","VBAT":"VBAT","J2GND":"GND","V5":"V5","FAN_M":"FAN_M","TACH":"","J4GND":"GND","SWIO":"SWIO_DBG","TX":"UART_TX","RX":"UART_RX"}
for k,(x,y) in sp.items(): pads.append(("PAD:"+k, nets[k], x, y, 1.0, 1.0))
others=[p for p in pads if p[0]!="Q2"]
# Q2 pad offsets (visual, mm) at rot0, relative to center; pads sizes approx
off={"pad1":(1.0,0.95,1.0,0.65),"pad2":(1.0,-0.95,1.0,0.65),"pad3":(-1.0,0.0,1.0,0.65)}
net={"pad1":"Q2_G","pad2":"GND","pad3":"FAN_M"}
def rot(dx,dy,r):
    r%=360
    if r==0: return dx,dy
    if r==90: return dy,-dx
    if r==180: return -dx,-dy
    if r==270: return -dy,dx
def dist(a,b):
    dx=max(0, abs(a[2]-b[2])-(a[4]+b[4])/2); dy=max(0, abs(a[3]-b[3])-(a[5]+b[5])/2)
    return math.hypot(dx,dy)
# component bbox check skip; use pad-level bbox only (approx)
def evalq(cx,cy,r):
    qpads=[]
    for k,(dx,dy,w,h) in off.items():
        rx,ry=rot(dx,dy,r)
        if r in (90,270): w,h=h,w
        qpads.append(("Q2",net[k],cx+rx,cy+ry,w,h))
    # overlaps with others pads?
    for q in qpads:
        for o in others:
            if dist(q,o)<=0.05: return None
    # also board bounds
    for q in qpads:
        if q[2]<0.5 or q[2]>19.5 or q[3]<0.5 or q[3]>19.5: return None
    d=min(dist(q,o) for q in qpads for o in others if not (q[1]==o[1] and q[1]))
    return d
best=[]
for r in (0,90,180,270):
    for xi in range(34,53):
        for yi in range(155,171):
            cx=xi/10; cy=yi/10
            d=evalq(cx,cy,r)
            if d is None: continue
            best.append((d,r,cx,cy))
best.sort(reverse=True)
for b in best[:12]: print("min-mismatch %.2f  rot %d  at (%.1f,%.1f)"%b)
