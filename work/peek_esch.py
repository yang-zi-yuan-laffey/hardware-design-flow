import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\hw\sch\Schematic3\P1.esch2")
t = p.read_text(encoding="utf-8", errors="replace")
print(len(t), t[:300].replace("\n"," ")[:300])
print("C9 count", t.count("C9"), "100nF", t.count("100nF"), "100 nF", t.count("100 nF"), "10uF", t.count("10uF"))
import re
for m in re.finditer(r"C9", t):
    print(m.start(), repr(t[max(0,m.start()-80):m.start()+80]))
    break
