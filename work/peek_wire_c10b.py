import pathlib, re
t = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\hw\sch\Schematic3\P1.esch2").read_text(encoding="utf-8", errors="replace")
segs = re.findall(r'"type":"LINE"[^}]*\}\|\|\{([^}]*)\}', t)
cnt=0
for s in segs:
    if '"startX":160' in s and '"startY":330' in s: print("FOUND 160,330:", s[:220]); cnt+=1
print("found", cnt)
for m in re.finditer(r'"startX":120,"startY":330', t):
    print(t[m.start()-200:m.start()+200].replace("\n"," ")[:350])
