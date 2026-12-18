from PIL import Image
import numpy as np
for n in ["PIC_7006","PIC_7007","PIC_7004","PIC_7005"]:
    im = Image.open(rf"C:\Users\28065\Desktop\{n}.bmp").convert("RGB")
    a = np.array(im).astype(int)
    ym = (a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)
    w = ym.copy(); w[:25,:]=False; w[186:,:]=False; w[:, :30]=False; w[:, 300:]=False
    ys,xs = np.where(w)
    span = ys.max()-ys.min()
    # 水平频率（过零）
    mid=[]
    for x in range(30,300):
        yy=np.where(w[:,x])[0]
        mid.append(yy.mean() if len(yy) else np.nan)
    mid=np.array(mid); mid=np.nan_to_num(mid, nan=np.nanmean(mid))
    m = mid - mid.mean()
    zc = np.where(np.diff(np.sign(m))!=0)[0]
    per = (np.diff(zc).mean()*2) if len(zc)>1 else float('nan')
    print(n, "span px", span, "-> div %.2f" % (span/20.25), "| zero-cross/2 period px %.1f" % per, "| y", ys.min(), ys.max(), "| pts", len(ys))
