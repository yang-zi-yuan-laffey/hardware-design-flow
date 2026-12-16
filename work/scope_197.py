from PIL import Image
import numpy as np
im = Image.open(r"C:\Users\28065\Desktop\PIC_197.bmp").convert("RGB")
a = np.array(im).astype(int)
for nm, m in (
    ("CH1", (a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)),
    ("CH2", (a[:,:,2]>150)&(a[:,:,1]>80)&(a[:,:,0]<120)),
):
    m = m.copy(); m[:25,:]=False; m[186:,:]=False; m[:, :30]=False; m[:, 300:]=False
    ys,xs = np.where(m)
    if len(ys)==0: print(nm, "none"); continue
    span = ys.max()-ys.min()
    print(nm, "y", ys.min(), ys.max(), "span", span, "px = %.2f div = %.0f mVpp" % (span/20.25, span/20.25*200))
# 去掉噪点：每列取中位
m = (a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)
m[:25,:]=False; m[186:,:]=False; m[:, :30]=False; m[:, 300:]=False
mid=[]
for x in range(30,300):
    yy=np.where(m[:,x])[0]
    mid.append(yy.mean() if len(yy) else np.nan)
mid=np.array(mid)
print("CH1 per-column mean: min %.1f max %.1f span %.1f px = %.0f mV" % (np.nanmin(mid), np.nanmax(mid), np.nanmax(mid)-np.nanmin(mid), (np.nanmax(mid)-np.nanmin(mid))/20.25*200))
