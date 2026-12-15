from PIL import Image
import numpy as np
for n in ["PIC_17","PIC_18"]:
    im = Image.open(rf"C:\Users\28065\Desktop\{n}.bmp").convert("RGB")
    a = np.array(im).astype(int)
    # 绘图区 y 23..185 (8 div, 20.25 px/div)
    print("==", n)
    # 黄色 CH1
    y1 = (a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)
    y1[:25,:]=False; y1[186:,:]=False; y1[:, :30]=False; y1[:, 300:]=False
    ys,xs = np.where(y1)
    if len(ys):
        span = ys.max()-ys.min()
        print(" CH1 yellow y:", ys.min(), ys.max(), "span", span, "div=%.2f"%(span/20.25))
    # 蓝色 CH2
    y2 = (a[:,:,2]>150)&(a[:,:,1]>80)&(a[:,:,0]<120)
    y2[:25,:]=False; y2[186:,:]=False; y2[:, :30]=False; y2[:, 300:]=False
    ys,xs = np.where(y2)
    if len(ys):
        span = ys.max()-ys.min()
        print(" CH2 blue y:", ys.min(), ys.max(), "span", span, "div=%.2f"%(span/20.25))
    # 采样一个周期内的极值，排除偶发噪声：每列取 min/max 后取 99 分位
    for name, mask in (("CH1",y1),("CH2",y2)):
        if mask.sum()==0: continue
        tops=[]; bots=[]
        for x in range(30,300):
            yy=np.where(mask[:,x])[0]
            if len(yy): tops.append(yy.min()); bots.append(yy.max())
        if tops:
            import numpy as np
            tops=np.array(tops); bots=np.array(bots)
            print(f" {name} per-col top p1={np.percentile(tops,1):.0f} bot p99={np.percentile(bots,99):.0f} -> span_px={np.percentile(bots,99)-np.percentile(tops,1):.0f}")
