from PIL import Image
import numpy as np
for n in ["PIC_4517","PIC_4518"]:
    im = Image.open(rf"C:\Users\28065\Desktop\{n}.bmp").convert("RGB")
    a = np.array(im).astype(int)
    ym = (a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)
    w = ym.copy(); w[:25,:]=False; w[186:,:]=False; w[:, :30]=False; w[:, 300:]=False
    ys,xs = np.where(w)
    span = ys.max()-ys.min()
    print(n, "y", ys.min(), ys.max(), "span", span, "px = %.2f div = %.0f mVpp @50mV/div" % (span/20.25, span/20.25*50))
    top=[];bot=[]
    for x in range(30,300):
        yy=np.where(w[:,x])[0]
        if len(yy): top.append(yy.min()); bot.append(yy.max())
    top=np.array(top); bot=np.array(bot)
    print("   core 5-95%%: %.0f mVpp" % ((np.percentile(bot,95)-np.percentile(top,5))/20.25*50))
