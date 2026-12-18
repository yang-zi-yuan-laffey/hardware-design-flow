from PIL import Image
import numpy as np
im = Image.open(r"C:\Users\28065\Desktop\PIC_2207.bmp").convert("RGB")
a = np.array(im).astype(int)
for nm,m in (("CH1",(a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)),
             ("CH2",(a[:,:,2]>150)&(a[:,:,1]>80)&(a[:,:,0]<120))):
    w=m.copy(); w[:25,:]=False; w[186:,:]=False; w[:, :30]=False; w[:, 300:]=False
    ys,xs=np.where(w)
    span=ys.max()-ys.min()
    print(nm, "y", ys.min(), ys.max(), "span", span, "px = %.2f div = %.0f mVpp @200mV/div" % (span/20.25, span/20.25*200))
    mid=[]
    for x in range(30,300):
        yy=np.where(w[:,x])[0]
        mid.append(yy.mean() if len(yy) else np.nan)
    mid=np.array(mid); mid=np.nan_to_num(mid, nan=np.nanmean(mid))
    mm=mid-mid.mean(); zc=np.where(np.diff(np.sign(mm))!=0)[0]
    print("   zc avg px %.1f -> period %.1f px -> %.1f us -> %.2f kHz" % (np.diff(zc).mean(), np.diff(zc).mean()*2, np.diff(zc).mean()*2/25*200, 1000/(np.diff(zc).mean()*2/25*200)))
