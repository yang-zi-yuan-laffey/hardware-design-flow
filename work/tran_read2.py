import csv, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\work\sim\results")
def load(name, col):
    with open(base/name, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    out = []
    for r in rows[1:]:
        try: out.append((float(r[0]), float(r[col])))
        except: continue
    return out
a = load("s32-audio-tran_v_aud_a_.csv", 1)
b = load("s32-audio-tran_v_aud_b_.csv", 1)
n = min(len(a), len(b))
tail = [(a[i][0], a[i][1], b[i][1]) for i in range(n) if a[i][0] >= 0.004]
if not tail: tail = [(a[i][0], a[i][1], b[i][1]) for i in range(max(0,n-2000), n)]
va = [t[1] for t in tail]; vb = [t[2] for t in tail]
d  = [t[1]-t[2] for t in tail]
print(f"样本: {len(tail)}")
print(f"A 路: {min(va):.4f}~{max(va):.4f} V，幅度 {(max(va)-min(va))/2*1000:.1f} mV")
print(f"B 路: {min(vb):.4f}~{max(vb):.4f} V，幅度 {(max(vb)-min(vb))/2*1000:.1f} mV")
print(f"差分: {min(d):.4f}~{max(d):.4f} V，幅度 {(max(d)-min(d))/2*1000:.1f} mV")
print(f"中点: A={sum(va)/len(va):.3f} V  B={sum(vb)/len(vb):.3f} V")
lsb = 5.0/1024
print(f"1 LSB = {lsb*1000:.2f} mV；差分峰峰 = {(max(d)-min(d))/lsb:.1f} 码")
