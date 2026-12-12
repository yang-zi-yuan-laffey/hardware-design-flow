import json, pathlib, collections
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
net_by_wire={}; segs=[]
for ln in lines:
    if ln.startswith('{"type":"LINE"'):
        b=ln.split("||",1)[1].rstrip("|")
        if not b.strip(): continue
        o=json.loads(b); segs.append((o.get("lineGroup"),o.get("startX"),o.get("startY"),o.get("endX"),o.get("endY")))
    if ln.startswith('{"type":"ATTR"'):
        b=ln.split("||",1)[1].rstrip("|")
        if not b.strip(): continue
        o=json.loads(b)
        if o.get("key")=="NET" and o.get("value") and o.get("parentId"): net_by_wire[o["parentId"]]=o["value"]
pt2net={}
for wid,x1,y1,x2,y2 in segs:
    n=net_by_wire.get(wid)
    if not n: continue
    for (x,y) in ((x1,y1),(x2,y2)):
        if x is None: continue
        pt2net[(round(float(x),2),round(float(y),2))]=n
d=json.loads((base/"pins9.json").read_text(encoding="utf-8-sig"))
lst=d if isinstance(d,list) else d["value"]
actual=collections.defaultdict(list); floating=[]
for info in lst:
    for pin in info["pins"]:
        k=(round(float(pin["x"]),2),round(float(pin["y"]),2))
        n=pt2net.get(k)
        if n: actual[n].append(f"{info['d']}.{pin['n']}")
        else: floating.append(f"{info['d']}.{pin['n']}")
print("器件:", len(lst), "网络:", len(actual), "连接点:", sum(len(v) for v in actual.values()))
EXP = {
 "GND":"C1.2,C10.2,C11.2,C2.2,C3.2,C6.2,C7.2,C8.2,J2.2,J4.2,Q2.2,R1.2,R3.2,R7.2,R9.2,U1.21,U1.4,U2.2",
 "V5":"C10.1,C11.1,C2.1,C3.1,C9.1,D1.1,D2.1,J3.1,R2.1,R6.1,U1.6",
 "VIN":"C1.1,L1.1,Q1.2,U2.4,U2.5","VIN_RAW":"F1.2,Q1.3","VBAT":"F1.1,J2.1",
 "SW":"D2.2,L1.2,U2.1","FB":"R2.2,R3.1,U2.3","FAN_M":"C9.2,D1.2,J3.2,Q2.3",
 "AUD_A":"C4.2,C7.1,R4.1,U1.11","AUD_B":"C5.2,C8.1,R5.1,U1.17",
 "BIAS":"C6.1,R4.2,R5.2,R6.2,R7.1","SPK_A":"C4.1,J1.1","SPK_B":"C5.1,J1.2",
 "FAN_PWM":"R8.1,U1.10","Q2_G":"Q2.1,R8.2,R9.1","Q1_G":"Q1.1,R1.1",
 "SWIO_R":"R10.1,U1.15","SWIO_DBG":"J4.3,R10.2","UART_TX":"J4.4,U1.19","UART_RX":"J4.5,U1.20",
}
bad=0
for net, exp in EXP.items():
    e=set(exp.split(",")); a=set(actual.get(net,[]))
    if e!=a:
        bad+=1; print(f"  ✗ {net}: 缺 {sorted(e-a)} 多 {sorted(a-e)}")
print("网表与设计一致" if bad==0 else f"不一致的网络: {bad}")
print("悬空:", sorted(floating))
