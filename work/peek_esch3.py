import pathlib, re
t = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\hw\sch\Schematic3\P1.esch2").read_text(encoding="utf-8", errors="replace")
for m in re.finditer(r'"value":"C9"', t):
    s = m.start()
    seg = t[max(0,s-600):s+600]
    print("FOUND at", s)
    print(seg.replace("\n"," ")[:1000])
    print("-----")
print("count value C9:", t.count('"value":"C9"'))
print("100nF contexts:")
for m in list(re.finditer("100nF", t))[:6]:
    print(repr(t[max(0,m.start()-200):m.start()+100])[:300])
