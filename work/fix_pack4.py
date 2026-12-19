import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\work\pack_layout.py")
s = p.read_text(encoding="utf-8")
add = '''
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
'''
idx = s.index("json.dump(res,")
s = s[:idx] + add + s[idx:]
p.write_text(s, encoding="utf-8")
