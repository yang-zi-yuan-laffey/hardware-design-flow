import csv, pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\work\sim\results\s32-audio-tran_v_aud_a_.csv")
with open(p, newline="", encoding="utf-8") as f:
    rows = list(csv.reader(f))
hdr = rows[0]; print("表头:", hdr)
data = []
for r in rows[1:]:
    try: data.append([float(x) for x in r])
    except: continue
print("点数:", len(data))
# 取最后 1ms 稳定段
tail = [r for r in data if r[0] >= 0.004]
if not tail: tail = data[-200:]
va = [r[1] for r in tail]; vb = [r[2] for r in tail]
print(f"A 路: min={min(va):.4f} max={max(va):.4f} 幅度={(max(va)-min(va))/2*1000:.1f} mV")
print(f"B 路: min={min(vb):.4f} max={max(vb):.4f} 幅度={(max(vb)-min(vb))/2*1000:.1f} mV")
diff = [a-b for a,b in zip(va,vb)]
print(f"差分: min={min(diff):.4f} max={max(diff):.4f} 幅度={(max(diff)-min(diff))/2*1000:.1f} mV")
print(f"中点: A={sum(va)/len(va):.3f} V, B={sum(vb)/len(vb):.3f} V")
# ADC 码值（10bit, 5V 参考）
lsb = 5.0/1024
print(f"1 LSB = {lsb*1000:.2f} mV；差分明细 = {(max(diff)-min(diff))/lsb:.1f} 码（峰峰）")
