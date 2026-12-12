import csv, pathlib, math
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\work\sim\results\s31-audio-ac_vm_aud_a_.csv")
with open(p, newline="", encoding="utf-8") as f:
    rows = list(csv.reader(f))
print("表头:", rows[0])
data = []
for r in rows[1:]:
    try:
        f0 = float(r[0]); g = float(r[1])
    except Exception:
        continue
    if f0 > 0:
        data.append((f0, g))
print("有效点数:", len(data))
def at(f):
    return min(data, key=lambda t: abs(t[0]-f))
for f in (10, 100, 300, 1000, 2000, 3000, 4000, 5000, 6000, 10000, 16000, 20000, 50000):
    fr, g = at(f)
    print(f"  {f:>6} Hz -> 增益 {g:.4f}  ({20*math.log10(g):+.1f} dB)")
