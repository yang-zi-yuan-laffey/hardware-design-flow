import pathlib, re, collections
t = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\hw\sch\Schematic3\P1.esch2").read_text(encoding="utf-8", errors="replace")
parts = re.findall(r'"partId":"([^"]+)"', t)
c = collections.Counter(parts)
print(len(parts), sum(c.values()))
for k,v in sorted(c.items(), key=lambda kv:-kv[1])[:20]:
    print(v, k)
# count COMPONENT records and how many are within 100..? 
comp = re.findall(r'"type":"COMPONENT"[^|]*\|\|\{([^}]*)"x":([-\d.]+)', t)
print("comp with x count", len(comp))
