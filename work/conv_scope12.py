from PIL import Image
import numpy as np
p = r"C:\Users\28065\Desktop\PIC_2510.bmp"
im = Image.open(p); print(im.size, im.mode)
im.convert("RGB").save(r"D:\大肥鱼工作区\circuit\work\PIC_2510.png")
im.resize((im.width*3, im.height*3), Image.NEAREST).save(r"D:\大肥鱼工作区\circuit\work\PIC_2510_big.png")
a = np.array(im.convert("RGB")).astype(int)
ym = (a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)
w=ym.copy(); w[:25,:]=False; w[186:,:]=False; w[:, :30]=False; w[:, 300:]=False
ys,xs=np.where(w)
if len(ys):
    span=ys.max()-ys.min()
    print("CH1 span", span, "px = %.2f div" % (span/20.25))
