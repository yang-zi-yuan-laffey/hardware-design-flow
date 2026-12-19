import pathlib, re
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\hw\sch\Schematic3\P1.esch2")
t = p.read_text(encoding="utf-8", errors="replace")
for d in ["C10","C9","C11","C6"]:
    print("==", d, t.count('"Designator":"%s"'%d), t.count('"value":"%s"'%d))
# find DESIGNATOR attribs
for m in re.finditer(r'"value":"C(9|10|11)"', t):
    s = m.start()
    seg = t[max(0,s-500):s+200].replace("\n"," ")
    print("...", seg[-500:][:400])
