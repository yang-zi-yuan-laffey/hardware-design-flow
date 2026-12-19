import json, pathlib
sizes = {r["d"]:(r["w"]/39.37, r["h"]/39.37) for r in json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\sizes.json", encoding="utf-8-sig"))["value"]}
plan = {
 'C4':(2.0,3.2),'C5':(4.0,3.2),'R6':(6.0,3.2),
 'R4':(2.0,4.4),'R5':(4.0,4.4),'R7':(6.0,4.4),
 'C7':(2.0,5.6),'C8':(4.0,5.6),'C6':(6.0,5.6),
 'U1':(5.2,9.6),'C11':(8.4,8.6),'R10':(8.4,9.8),
 'Q2':(4.2,13.8),'R9':(7.5,12.9),'R8':(7.5,14.1),'D1':(5.0,16.6),'C9':(8.4,16.6),
 'F1':(15.5,2.2),'U2':(15.5,4.8),'L1':(11.5,3.2),'D2':(11.5,5.3),'Q1':(12.0,7.8),
 'C1':(17.8,4.8),'C2':(17.8,6.0),'C3':(17.8,7.2),'C10':(17.8,8.4),'R2':(17.8,9.6),'R3':(17.8,10.8),'R1':(15.0,9.8),
}
pads = {'SPK_A':(2.0,1.0),'SPK_B':(3.6,1.0),'VBAT':(15.0,1.0),'J2GND':(16.6,1.0),'V5':(2.0,19.0),'FAN_M':(3.6,19.0),'TACH':(5.2,19.0),'J4GND':(10.0,19.0),'SWIO':(11.6,19.0),'TX':(13.2,19.0),'RX':(14.8,19.0)}
boxes=[]
for d,(x,y) in plan.items():
    w,h=sizes[d]; boxes.append((d,x-w/2,y-h/2,x+w/2,y+h/2))
for k,(x,y) in pads.items(): boxes.append((k,x-.5,y-.5,x+.5,y+.5))
n=0
for b in boxes:
    if b[1]<0 or b[2]<0 or b[3]>20 or b[4]>20: print("OUT",b[0],[round(v,2) for v in b[1:]])
for i in range(len(boxes)):
    for j in range(i+1,len(boxes)):
        a,b=boxes[i],boxes[j]
        if a[1]<b[3]-0.01 and b[1]<a[3]-0.01 and a[2]<b[4]-0.01 and b[2]<a[4]-0.01:
            print("OVERLAP",a[0],b[0], round(min(a[3],b[3])-max(a[1],b[1]),2), round(min(a[4],b[4])-max(a[2],b[2]),2)); n+=1
# min gaps
gaps=[]
for i in range(len(boxes)):
    for j in range(i+1,len(boxes)):
        a,b=boxes[i],boxes[j]
        dx=max(a[1]-b[3], b[1]-a[3]); dy=max(a[2]-b[4], b[2]-a[4])
        g=max(dx,dy)
        if g>=0: gaps.append((g,a[0],b[0]))
gaps.sort()
print("overlaps",n,"min gaps:",[(round(g,2),a,b) for g,a,b in gaps[:6]])
json.dump(plan, open(r"D:\大肥鱼工作区\circuit\work\eda\A2_plan.json","w"))
json.dump(pads, open(r"D:\大肥鱼工作区\circuit\work\eda\A2_pads.json","w"))
print("ok")
