from PIL import Image
import numpy as np
for n in ["PIC_2365","PIC_2366"]:
    im = Image.open(rf"C:\Users\28065\Desktop\{n}.bmp").convert("RGB")
    a = np.array(im).astype(int)
    ym = (a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)
    w = ym.copy(); w[:25,:]=False; w[186:,:]=False; w[:, :30]=False; w[:, 300:]=False
    ys,xs = np.where(w)
    span = ys.max()-ys.min()
    print(n)
    print("  y range", ys.min(), ys.max(), "span", span, "px")
    print("  Vpp = %.1f mV (100mV/div, 20.25px/div)" % (span/20.25*100))
    # 频率：估算周期像素
    mid=[]
    for x in range(30,300):
        yy=np.where(w[:,x])[0]
        mid.append(yy.mean() if len(yy) else np.nan)
    mid=np.array(mid)
    mid=np.nan_to_num(mid, nan=np.nanmean(mid))
    # 过零法
    m = mid - mid.mean()
    zc = np.where(np.diff(np.sign(m))!=0)[0]
    if len(zc)>=2:
        # 20/25 px per div 水平
        print("  zero crossings px:", zc[:8], "period px ~", np.diff(zc).mean() if len(zc)>1 else None)
