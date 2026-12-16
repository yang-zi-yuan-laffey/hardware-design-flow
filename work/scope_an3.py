from PIL import Image
import numpy as np
for n in ["PIC_9182","PIC_9183","PIC_9184"]:
    im = Image.open(rf"C:\Users\28065\Desktop\{n}.bmp").convert("RGB")
    a = np.array(im).astype(int)
    print("==", n)
    # 任何亮色（非背景/网格/文字），只看绘图区
    lum = a.mean(axis=2)
    bright = lum > 150
    bright[:25,:]=False; bright[186:,:]=False; bright[:, :30]=False; bright[:, 300:]=False
    ys,xs = np.where(bright)
    print(" bright y span:", ys.min(), ys.max(), "px:", ys.max()-ys.min())
    # 逐列
    tops=[]; bots=[]; cols=[]
    for x in range(30,300):
        yy = np.where(bright[:,x])[0]
        if len(yy):
            tops.append(yy.min()); bots.append(yy.max()); cols.append(x)
    tops=np.array(tops); bots=np.array(bots)
    print(" per-col min(top)=%d max(bot)=%d -> span %d px = %.1f mV" % (tops.min(), bots.max(), bots.max()-tops.min(), (bots.max()-tops.min())/20.25*200))
    big = sorted(zip(bots-tops, cols), reverse=True)[:6]
    print(" biggest col spans:", big)
