import json, math
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump7.json",encoding="utf-8-sig"))
S=39.37
pads=[]
for c in j["components"]:
    for p in c["pads"]:
        pads.append((c["designator"], p.get("net",""), p["x"]/S, -p["y"]/S, p.get("width",0)/S, p.get("height",0)/S))
sp=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A2_pads.json"))
nets={"SPK_A":"SPK_A","SPK_B":"SPK_B","VBAT":"VBAT","J2GND":"GND","V5":"V5","FAN_M":"FAN_M","TACH":"","J4GND":"GND","SWIO":"SWIO_DBG","TX":"UART_TX","RX":"UART_RX"}
for k,(x,y) in sp.items(): pads.append(("PAD:"+k, nets[k], x, y, 1.0, 1.0))
def dist(a,b):
    dx=max(0, abs(a[2]-b[2])-(a[4]+b[4])/2); dy=max(0, abs(a[3]-b[3])-(a[5]+b[5])/2)
    return math.hypot(dx,dy)
for d in ["Q1","Q2","D1","D2","F1","L1"]:
    mine=[p for p in pads if p[0]==d]; others=[p for p in pads if p[0]!=d]
    pairs=sorted((dist(a,b),a,b) for a in mine for b in others)
    print("=== ",d, " nearest:", ("%.2f %s -> %s (%s)"%(pairs[0][0],d,pairs[0][2][0]+"."+str(pairs[0][2][1]), "SAME" if pairs[0][1][1]==pairs[0][2][1] and pairs[0][1][1] else "DIFF")))
    for dd,a,b in pairs[:4]:
        same=(a[1]==b[1] and a[1]!="")
        print("   %.2f  %s <-> %s(%s) %s" % (dd, a[1], b[0], b[1], "SAME" if same else "DIFF"))
