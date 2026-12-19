import pathlib, re, collections
t = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\hw\sch\Schematic3\P1.esch2").read_text(encoding="utf-8", errors="replace")
parts = re.findall(r'"type":"COMPONENT"[^}]*\}\}\|\|\{("partId":"[^"]+")', t)
print(len(parts), parts[:5])
c = collections.Counter(parts)
print([ (k,v) for k,v in c.items() if v>1 ][:10])
for k,v in c.items():
    if 'C513772' in k or 'C36626211' in k or 'GRM' in k:
        print(k, v)
# look at the C6 record to compare: find component whose designator attribute C6
i = t.find('"value":"C6"')
seg = t[max(0,i-3000):i+100]
# print the last COMPONENT record before it
j = seg.rfind('"type":"COMPONENT"')
print(seg[j:j+420].replace("\n"," "))
