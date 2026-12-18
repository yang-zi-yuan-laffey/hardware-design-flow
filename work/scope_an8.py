from PIL import Image
import numpy as np
for n in ["PIC_9079","PIC_9080","PIC_9081"]:
    im = Image.open(rf"C:\Users\28065\Desktop\{n}.bmp").convert("RGB")
    a = np.array(im).astype(int)
    y1 = (a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)
    y2 = (a[:,:,2]>150)&(a[:,:,1]>80)&(a[:,:,0]<120)
    print("==", n)
    for nm,m in (("CH1",y1),("CH2",y2)):
        w = m.copy(); w[:25,:]=False; w[186:,:]=False; w[:, :30]=False; w[:, 300:]=False
        ys,xs = np.where(w)
        if len(ys)==0: print("  ",nm,"none"); continue
        span = ys.max()-ys.min()
        print("  %s y %d..%d span %dpx = %.2f div -> %.0f mVpp @displayed scale" % (nm, ys.min(), ys.max(), span, span/20.25, span/20.25*1000))
        # 过零测频
        mid=[]
        for x in range(30,300):
            yy=np.where(w[:,x])[0]
            mid.append(yy.mean() if len(yy) else np.nan)
        mid=np.array(mid); mid=np.nan_to_num(mid, nan=np.nanmean(mid))
        mm = mid-mid.mean()
        zc=np.where(np.diff(np.sign(mm))!=0)[0]
        if len(zc)>1: print("     zero-cross间隔 px avg %.1f -> %.2f div %s" % (np.diff(zc).mean(), np.diff(zc).mean()/25.0, ""))
