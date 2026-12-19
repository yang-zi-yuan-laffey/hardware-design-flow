import pathlib, re
t = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\hw\sch\Schematic3\P1.esch2").read_text(encoding="utf-8", errors="replace")
for d in ["C6","C9","C10","C11"]:
    print(d, t.count('"value":"%s"'%d), "Designator key hits:", t.count('"key":"Designator","value":"%s"'%d))
# component records (COMPONENT type) with designator C10
for m in re.finditer(r'"type":"COMPONENT"', t):
    seg = t[m.start():m.start()+700]
    if '"C10"' in seg or "C10" in seg[:300]:
        print("COMPONENT:", seg.replace("\n"," ")[:400])
