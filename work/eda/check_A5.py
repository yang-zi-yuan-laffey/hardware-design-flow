import json
sizes = {r["d"]:(r["w"]/39.37, r["h"]/39.37) for r in json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\sizes.json", encoding="utf-8-sig"))["value"]}
plan = {
 # U1 group, U1 moved left (5.8,10)
 "U1":(5.8,10.0,0),
 "C5":(4.4,6.4,90),"C8":(6.2,6.4,-90),"R5":(8.0,6.4,-90),
 "R10":(9.2,8.8,0),"C4":(9.2,10.0,180),"C7":(9.2,11.2,0),"R4":(9.2,12.4,0),
 "C11":(5.0,13.6,90),"R8":(6.6,13.6,90),
 # bias column (outside ring)
 "R6":(2.2,8.8,0),"R7":(2.2,10.0,180),"C6":(2.2,11.2,180),
 # U2 group
 "U2":(14.8,9.4,0),
 "C2":(13.2,6.6,-90),"C1":(15.0,6.6,-90),"C3":(16.8,6.6,-90),
 "C10":(17.3,8.5,0),"R2":(17.3,10.2,180),"R3":(17.3,11.9,0),
 "L1":(11.7,9.7,0),"D2":(14.0,12.4,0),
 # input protection
 "F1":(17.4,2.2,0),"Q1":(17.0,4.2,0),"R1":(14.0,4.7,0),
 # fan
 "Q2":(5.0,16.2,0),"R9":(8.1,16.2,0),"D1":(11.5,16.2,0),"C9":(15.2,16.2,0),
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
            print("OVERLAP",a[0],b[0], round(min(a[3],b[3])-max(a[1],b[1]),2), round(min(a[4],b[4])-max(a[2],b[2]),2)); n+=1
gaps=[]
for i in range(len(boxes)):
    for j in range(i+1,len(boxes)):
        a,b=boxes[i],boxes[j]
        dx=max(a[1]-b[3], b[1]-a[3]); dy=max(a[2]-b[4], b[2]-a[4]); g=max(dx,dy)
        if g>=0: gaps.append((g,a[0],b[0]))
gaps.sort()
print("overlaps",n,"min gaps:",[(round(g,2),a,b) for g,a,b in gaps[:10]])
json.dump(plan, open(r"D:\大肥鱼工作区\circuit\work\eda\A5_plan.json","w"))
print(len(plan))
