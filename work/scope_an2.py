from PIL import Image
import numpy as np
for n in ["PIC_9182","PIC_9183","PIC_9184"]:
    im = Image.open(rf"C:\Users\28065\Desktop\{n}.bmp").convert("RGB")
    a = np.array(im).astype(int)
    print("==", n)
    # 黄色
    y1 = (a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)
    y1[:25,:]=False; y1[186:,:]=False; y1[:, :30]=False; y1[:, 300:]=False
    # 蓝色
    y2 = (a[:,:,2]>150)&(a[:,:,1]>80)&(a[:,:,0]<120)
    y2[:25,:]=False; y2[186:,:]=False; y2[:, :30]=False; y2[:, 300:]=False
    for nm,m in (("CH1",y1),("CH2",y2)):
        ys,xs = np.where(m)
        if len(ys)==0: print(" ",nm,"none"); continue
        span = ys.max()-ys.min()
        # 中位数（基线）与 99.5 分位
        print("  %s y %d..%d span %dpx = %.1f div = %.1f mVpp (%d px)" % (nm, ys.min(), ys.max(), span, span/20.25, span/20.25*200, len(ys)))
