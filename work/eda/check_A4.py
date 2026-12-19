import json
sizes = {r["d"]:(r["w"]/39.37, r["h"]/39.37) for r in json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\sizes.json", encoding="utf-8-sig"))["value"]}
plan = {
 "U1":(10.0,10.0,0),
 "C5":(8.6,6.4,90),"C8":(10.4,6.4,-90),"R5":(12.2,6.4,-90),
 "R10":(13.4,8.8,0),"C4":(13.4,10.0,180),"C7":(13.4,11.2,0),"R4":(13.4,12.4,0),
 "C11":(9.2,13.6,90),"R8":(10.8,13.6,90),
 "F1":(17.2,2.2,0),"Q1":(17.0,4.6,0),"R1":(13.9,5.6,0),
 "U2":(16.0,8.0,0),"L1":(18.6,8.0,0),"D2":(17.1,10.6,0),
 "C1":(15.2,12.2,0),"C2":(16.9,12.2,0),"C3":(18.6,12.2,0),
 "C10":(15.2,13.4,0),"R2":(16.9,13.4,0),"R3":(18.6,13.4,0),
 "R6":(3.0,8.0,0),"R7":(3.0,9.2,0),"C6":(3.0,10.4,0),
 "Q2":(4.0,16.0,0),"R9":(6.8,15.0,0),"D1":(9.0,16.2,0),"C9":(13.6,16.2,0),
}
pads = json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A2_pads.json"))
boxes=[]
for d,(x,y,r) in plan.items():
    w,h=sizes[d]
    if abs(r)==90: w,h=h,w
    boxes.append((d,x-w/2,y-h/2,x+w/2,y+h/2))
for k,(x,y) in pads.items(): boxes.append((k,x-.5,y-.5,x+.5,y+.5))
n=0
for b in boxes:
    if b[1]<0 or b[2]<0 or b[3]>20 or b[4]>20: print("OUT",b[0],[round(v,2) for v in b[1:]])
for i in range(len(boxes)):
    for j in range(i+1,len(boxes)):
        a,b=boxes[i],boxes[j]
        if a[1]<b[3]-0.01 and b[1]<a[3]-0.01 and a[2]<b[4]-0.01 and b[2]<a[4]-0.01:
            print("OVERLAP",a[0],b[0]); n+=1
gaps=[]
for i in range(len(boxes)):
    for j in range(i+1,len(boxes)):
        a,b=boxes[i],boxes[j]
        dx=max(a[1]-b[3], b[1]-a[3]); dy=max(a[2]-b[4], b[2]-a[4]); g=max(dx,dy)
        if g>=0: gaps.append((g,a[0],b[0]))
gaps.sort()
print("overlaps",n,"min gaps:",[(round(g,2),a,b) for g,a,b in gaps[:8]])
json.dump(plan, open(r"D:\大肥鱼工作区\circuit\work\eda\A4_plan.json","w"))
print(len(plan))
