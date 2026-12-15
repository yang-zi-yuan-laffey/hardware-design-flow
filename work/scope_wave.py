from PIL import Image
import numpy as np
for n in ["PIC_5177","PIC_5178"]:
    im = Image.open(rf"C:\Users\28065\Desktop\{n}.bmp").convert("RGB")
    a = np.array(im).astype(int)
    ym = (a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)
    # 左边缘黄色通道标记的位置
    left = ym[:, 0:14]
    ys_l = np.where(left)[0]
    print("==", n)
    print(" left-marker y:", (ys_l.min(), ys_l.max()) if len(ys_l) else None, "mid=%.1f"%np.median(ys_l) if len(ys_l) else "")
    # 波形区：x 30..300, y 25..185
    w = ym.copy(); w[:25,:]=False; w[186:,:]=False; w[:, :30]=False; w[:, 300:]=False
    ys,xs = np.where(w)
    print(" wave y range:", ys.min(), ys.max(), "span:", ys.max()-ys.min(), "-> div:", (ys.max()-ys.min())/20.25, "-> Vpp@2V/div:", (ys.max()-ys.min())/20.25*2)
    # 每个 x 的上沿/下沿
    for x in range(30,300,15):
        yy = np.where(w[:,x])[0]
        if len(yy): print("  x=%d top=%d bot=%d"%(x, yy.min(), yy.max()))
