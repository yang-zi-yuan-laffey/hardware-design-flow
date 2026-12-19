from PIL import Image
import numpy as np
for n in ["PIC_7545","PIC_9927"]:
    im = Image.open(rf"C:\Users\28065\Desktop\{n}.bmp").convert("RGB")
    a = np.array(im).astype(int)
    print("==", n)
    for nm,m in (("CH1",(a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)),
                 ("CH2",(a[:,:,2]>150)&(a[:,:,1]>80)&(a[:,:,0]<120))):
        w=m.copy(); w[:25,:]=False; w[186:,:]=False; w[:, :30]=False; w[:, 300:]=False
        ys,xs=np.where(w)
        print(" ", nm, "span %.2f div" % ((ys.max()-ys.min())/20.25), "y", ys.min(), ys.max())
        col_top=[]
        for x in range(30,300):
            yy=np.where(w[:,x])[0]
            if len(yy): col_top.append((x, yy.min()))
        ct=np.array(col_top)
        rises=[]; 
        for i in range(1,len(ct)):
            if ct[i,1] < 60 and ct[i-1,1] >= 60: rises.append(ct[i,0])
        if len(rises)>2: print("    rise period %.1f px -> %.1f us" % (np.diff(rises).mean(), np.diff(rises).mean()/25*200))
