from PIL import Image
import numpy as np
im = Image.open(r"D:\大肥鱼工作区\circuit\work\PIC_4142.png").convert("RGB")
a = np.array(im).astype(int)
for nm,m in (("CH1",(a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)),
             ("CH2",(a[:,:,2]>150)&(a[:,:,1]>80)&(a[:,:,0]<120))):
    w=m.copy(); w[:25,:]=False; w[186:,:]=False; w[:, :30]=False; w[:, 300:]=False
    ys,xs=np.where(w)
    print(nm, "span %.2f div" % ((ys.max()-ys.min())/20.25), "y", ys.min(), ys.max())
    ct=[]
    for x in range(30,300):
        yy=np.where(w[:,x])[0]
        if len(yy): ct.append((x,yy.min()))
    ct=np.array(ct)
    thr=ct[:,1].mean()
    rises=[ct[i,0] for i in range(1,len(ct)) if ct[i,1]<thr<=ct[i-1,1]]
    falls=[ct[i,0] for i in range(1,len(ct)) if ct[i,1]>thr>=ct[i-1,1]]
    print("   rises",rises[:8],"falls",falls[:8])
    if len(rises)>2:
        d=np.diff(rises).mean(); print("   period %.1f px -> %.0f us -> f=%.0f Hz"%(d, d/25*100, 1e6/(d/25*100)))
