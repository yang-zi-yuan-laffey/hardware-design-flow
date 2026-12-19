import pathlib, re
t = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\hw\sch\Schematic3\P1.esch2").read_text(encoding="utf-8", errors="replace")
# find records containing both 120 and 330 coordinates near WIRE
for m in re.finditer(r'"type":"WIRE"', t):
    seg = t[m.start():m.start()+700]
    if "330" in seg and ("120" in seg or "160" in seg):
        print(seg.replace("\n"," ")[:500]); print("----")
        break
print("WIRE count", t.count('"type":"WIRE"'))
# find C10-related symbol record
for m in re.finditer(r'"value":"C10"', t):
    print("C10 at", m.start())
