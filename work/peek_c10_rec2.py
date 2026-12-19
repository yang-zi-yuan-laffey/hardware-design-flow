import pathlib, re
t = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\hw\sch\Schematic3\P1.esch2").read_text(encoding="utf-8", errors="replace")
for pid in ["1811f4f1ffa77faa", "d3a342449d47c215", "02a7ec7eb7685c63"]:
    i = t.find(pid)
    print("==", pid, "at", i)
    if i>=0:
        print(t[max(0,i-400):i+400].replace("\n"," ")[:700])
# types count around component
import collections
types = collections.Counter(re.findall(r'"type":"([A-Z_]+)"', t))
print(types.most_common(12))
