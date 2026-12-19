import json, pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\hw\sch\Schematic3\P1.esch2")
t = p.read_text(encoding="utf-8", errors="replace")
parts = t.split("|")
print("parts", len(parts))
for i, x in enumerate(parts):
    if "C9" in x and len(x) < 4000:
        print("---- part", i, "len", len(x))
        print(x[:1500])
