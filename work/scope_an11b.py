from PIL import Image
import numpy as np
for n in ["PIC_7545","PIC_9927"]:
    im = Image.open(rf"D:\大肥鱼工作区\circuit\work\{n}.png").convert("RGB")
    a = np.array(im).astype(int)
    print("==", n)
    for nm,m in (("CH1",(a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)),
                 ("CH2",(a[:,:,2]>150)&(a[:,:,1]>80)&(a[:,:,0]<120))):
        w=m.copy(); w[:25,:]=False; w[186:,:]=False; w[:, :30]=False; w[:, 300:]=False
        ys,xs=np.where(w)
        print(" ", nm, "span %.2f div" % ((ys.max()-ys.min())/20.25), "y", ys.min(), ys.max())
