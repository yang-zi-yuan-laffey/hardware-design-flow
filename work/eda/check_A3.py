import json, pathlib
sizes = {r["d"]:(r["w"]/39.37, r["h"]/39.37) for r in json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\sizes.json", encoding="utf-8-sig"))["value"]}
# ring: top row 7, bottom row 8, left col 3, right col 3 ; plus 7 big parts
plan = {}
top = ["C4","R4","C7","C6","C8","R5","C5"]
for i,d in enumerate(top): plan[d] = (4.6+i*1.8, 6.8, 0)
bot = ["C1","C2","C3","C10","R2","R3","R8","R9"]
for i,d in enumerate(bot): plan[d] = (4.6+i*1.8, 13.2, 0)
for i,d in enumerate(["R6","R7","C9"]): plan[d] = (6.0, 8.3+i*1.7, 90)
for i,d in enumerate(["C11","R10","R1"]): plan[d] = (14.0, 8.3+i*1.7, 90)
big = {"U1":(10.0,10.0,0),"U2":(10.0,4.0,0),"L1":(6.0,3.0,0),"D2":(6.0,4.65,0),"F1":(13.5,2.6,0),"Q1":(13.5,4.7,0),"Q2":(6.0,15.2,0),"D1":(6.0,17.5,0)}
plan.update(big)
pads = json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A2_pads.json"))
boxes=[]
for d,(x,y,r) in plan.items():
    w,h=sizes[d]
    if r==90: w,h=h,w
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
print("overlaps",n,"min gaps:",[(round(g,2),a,b) for g,a,b in gaps[:6]])
json.dump(plan, open(r"D:\大肥鱼工作区\circuit\work\eda\A3_plan.json","w"))
print("n",len(plan))
