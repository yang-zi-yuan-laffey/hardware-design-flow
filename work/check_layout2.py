import json
sizes = {r['d']:(r['w']/39.37, r['h']/39.37) for r in json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\sizes.json", encoding="utf-8-sig"))['value']}
plan = {
 'C4':(1.0,2.2,90),'R4':(1.0,3.67,90),'C7':(1.0,5.14,90),
 'C5':(2.3,2.2,90),'R5':(2.3,3.67,90),'C8':(2.3,5.14,90),
 'R6':(3.9,2.2,90),'R7':(3.9,3.67,90),'C6':(3.9,5.14,90),
 'F1':(6.9,1.7,0),'R1':(5.0,1.9,0),'Q1':(10.3,2.3,0),'C1':(5.1,3.2,90),'L1':(6.6,3.5,0),'D2':(8.3,4.6,90),'C10':(4.9,4.8,0),
 'U2':(10.3,5.3,0),'C2':(9.0,7.3,0),'C3':(10.8,7.4,0),'R2':(6.9,5.9,0),'R3':(6.9,6.5,0),
 'U1':(4.6,8.6,0),'C11':(7.2,8.7,90),'R10':(7.2,10.3,90),'R8':(5.2,10.9,0),'R9':(3.6,10.95,0),
 'Q2':(2.0,12.55,0),'D1':(6.0,11.9,0),'C9':(4.6,13.5,0),
}
pads = {'SPK_A':(1.2,0.9),'SPK_B':(2.5,0.9),'VBAT':(3.0,0.9),'J2GND':(4.4,0.9),'V5p':(1.2,14.35),'FAN_Mp':(2.4,14.35),'TACH':(3.6,14.35),'J4GND':(6.6,14.35),'SWIO':(7.8,14.35),'TX':(9.0,14.35),'RX':(10.2,14.35)}
boxes=[]
for d,(x,y,r) in plan.items():
    w,h = sizes[d]
    if r==90: w,h=h,w
    boxes.append((d,x-w/2,y-h/2,x+w/2,y+h/2))
for k,(x,y) in pads.items(): boxes.append((k,x-.5,y-.5,x+.5,y+.5))
for b in boxes:
    if b[1]<0 or b[2]<0 or b[3]>12 or b[4]>15: print("OUT", b[0], [round(v,2) for v in b[1:]])
n=0
for i in range(len(boxes)):
    for j in range(i+1,len(boxes)):
        a,b=boxes[i],boxes[j]
        if a[1]<b[3]-0.02 and b[1]<a[3]-0.02 and a[2]<b[4]-0.02 and b[2]<a[4]-0.02:
            print("OVERLAP", a[0], b[0]); n+=1
print("overlaps:", n, "boxes:", len(boxes))
import json as J
J.dump(plan, open(r"D:\大肥鱼工作区\circuit\work\eda\placement_plan.json","w"))
J.dump(pads, open(r"D:\大肥鱼工作区\circuit\work\eda\pad_plan.json","w"))
