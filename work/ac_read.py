import csv, pathlib, math
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\work\sim\results\s31-audio-ac_vm_aud_a_.csv")
rows = list(csv.reader(p))
print("表头:", rows[0])
data = []
for r in rows[1:]:
    try: data.append((float(r[0]), float(r[1])))
    except: pass
print("点数:", len(data), "频率范围:", data[0][0], "~", data[-1][0])
def at(f):
    best = min(data, key=lambda t: abs(t[0]-f))
    return best
for f in (100, 1000, 2000, 3000, 4000, 5000, 6000, 10000, 16000, 20000):
    fr, g = at(f)
    print(f"  {f:>6} Hz -> 增益 {g:.4f} ({20*math.log10(g) if g>0 else -99:.2f} dB)")
