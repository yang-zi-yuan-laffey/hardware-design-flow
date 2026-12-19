import json
sizes = {r["d"]:(r["w"]/39.37, r["h"]/39.37) for r in json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\sizes.json", encoding="utf-8-sig"))["value"]}
W,H = 12.0, 15.0
GAP = 0.25
pads = {k:(v[0],v[1]) for k,v in json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\pad_plan.json")).items()}
placed = []
for k,(x,y) in pads.items():
    placed.append(("PAD:"+k, x-0.5, y-0.5, x+0.5, y+0.5))
ZA = (0.3, 1.6, 4.3, 7.0)
ZB = (4.4, 1.1, 11.8, 7.2)
groups = {
 "A": ["C4","C5","R4","R5","C7","C8","R6","R7","C6"],
 "B": ["U2","Q1","D2","L1","F1","C1","C10","C2","C3","R2","R3","R1"],
}
fixed = {
 "U1": (3.55, 9.3),
 "C11": (5.95, 8.4, 90),
 "R10": (5.95, 10.2, 90),
 "Q2": (8.9, 9.1),
 "D1": (8.9, 11.45),
 "C9": (11.5, 9.9, 90),
 "R8": (8.3, 12.7),
 "R9": (10.1, 12.7),
}
def box(name, x, y, rot, w, h):
    if rot == 90: w, h = h, w
    return (x-w/2, y-h/2, x+w/2, y+h/2)
def clash(b, placed, gap):
    for e in placed:
        a = e[1:]
        if b[0] < a[2]+gap and a[0] < b[2]+gap and b[1] < a[3]+gap and a[1] < b[3]+gap:
            return True
    return False
for n,v in fixed.items():
    if len(v)==3: x,y,rot = v
    else: x,y = v; rot=0
    w,h = sizes[n]
    b = box(n,x,y,rot,w,h)
    if clash(b, placed, GAP): print("FIXED CLASH", n, [round(t,2) for t in b])
    if b[0]<0 or b[1]<0 or b[2]>W or b[3]>H: print("FIXED OUT", n)
    placed.append((n,*b))
def pack(names, zone):
    out = {}
    x0,y0,x1,y1 = zone
    for n in names:
        w0,h0 = sizes[n]
        done = None
        for rot in (0,90):
            w,h = (h0,w0) if rot==90 else (w0,h0)
            yy = y0
            while yy + h <= y1 + 1e-6 and done is None:
                xx = x0
                while xx + w <= x1 + 1e-6:
                    b = (xx, yy, xx+w, yy+h)
                    if not clash(b, placed, GAP):
                        done = (round((b[0]+b[2])/2,2), round((b[1]+b[3])/2,2), rot, b); break
                    xx += 0.1
                yy += 0.1
            if done: break
        if done:
            placed.append((n,*done[3])); out[n]=done[:3]
        else:
            print("FAIL pack", n, zone)
    return out
res = {}
res.update(pack(groups["A"], ZA))
res.update(pack(groups["B"], ZB))
print("packed A/B:", len(res))
for k,v in res.items(): print(k, v)

left = [n for n in groups["A"]+groups["B"] if n not in res]
print("LEFT:", left)
res2 = pack(left, (0.3, 1.6, 11.8, 13.8))
res.update(res2)
print("after global: packed", len(res), "left", [n for n in groups["A"]+groups["B"] if n not in res])
for k,v in res.items(): print(k, v)

targets = {"R1": (10.0, 3.6), "R2": (7.4, 4.2), "R3": (7.4, 5.0), "C3": (5.4, 4.2)}
res2 = {}
for n in left:
    w0,h0 = sizes[n]
    best = None
    for rot in (0,90):
        w,h = (h0,w0) if rot==90 else (w0,h0)
        yy = 1.6
        while yy + h <= 13.8:
            xx = 0.3
            while xx + w <= 11.8:
                b = (xx, yy, xx+w, yy+h)
                if not clash(b, placed, GAP):
                    cx, cy = (b[0]+b[2])/2, (b[1]+b[3])/2
                    tx,ty = targets[n]
                    d = (cx-tx)**2 + (cy-ty)**2
                    if best is None or d < best[0]:
                        best = (d, round(cx,2), round(cy,2), rot, b)
                xx += 0.1
            yy += 0.1
    if best:
        res2[n] = best[1:4]; placed.append((n,*best[4]))
    else: print("no spot", n)
res.update(res2)
print("near-packed:", res2)
json.dump(res, open(r"D:\大肥鱼工作区\circuit\work\eda\pack_result.json","w"))
