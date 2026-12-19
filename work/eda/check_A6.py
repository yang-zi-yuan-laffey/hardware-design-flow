import json
base=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A5_plan.json"))
plan={k:list(v) for k,v in base.items()}
# spread Q1/R1 (top area), D2, Q2/R9/D1/C9
plan["Q1"]=[11.0,4.0,0]
plan["R1"]=[13.8,3.0,0]
plan.pop("F1"); plan["F1"]=[17.4,2.2,0]
plan["D2"]=[13.4,13.5,0]
plan["Q2"]=[4.4,16.8,0]
plan["R9"]=[8.5,16.6,0]
plan["D1"]=[12.3,16.8,0]
plan["C9"]=[16.4,16.8,0]
sizes = {r["d"]:(r["w"]/39.37, r["h"]/39.37) for r in json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\sizes.json", encoding="utf-8-sig"))["value"]}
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
print("overlaps",n,"min gaps:",[(round(g,2),a,b) for g,a,b in gaps[:12]])
# check new spacing for the loose parts
for d in ["Q1","F1","R1","D2","Q2","R9","D1","C9"]:
    me=[b for b in boxes if b[0]==d][0]
    near=sorted([(round(max(max(a[1]-me[3],me[1]-a[3]), max(a[2]-me[4],me[2]-a[4])),2),a[0]) for a in boxes if a[0]!=d])[:3]
    print(d,"nearest gaps",near)
json.dump(plan, open(r"D:\大肥鱼工作区\circuit\work\eda\A6_plan.json","w"))
