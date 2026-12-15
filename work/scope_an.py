from PIL import Image
import numpy as np
for n in ["PIC_5177","PIC_5178"]:
    im = Image.open(rf"C:\Users\28065\Desktop\{n}.bmp").convert("RGB")
    a = np.array(im)
    # yellow trace: high R,G, low B
    m = (a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)
    ys, xs = np.where(m)
    print(n, "yellow px", len(ys))
    # 只看绘图区（去掉顶部菜单 / 底部按钮）
    keep = (ys>25)&(ys<190)&(xs>20)&(xs<315)
    ys2, xs2 = ys[keep], xs[keep]
    print("  y range:", ys2.min(), ys2.max(), " x range:", xs2.min(), xs2.max(), " px span:", ys2.max()-ys2.min())
    # 找网格点（灰色/白色点）
    # 打印若干列上的黄色 y 位置，看波形形状
    cols = range(40, 300, 20)
    for c in cols:
        yy = ys2[xs2==c]
        yy2 = ys[xs==c]
        print("   x=%d ys=%s" % (c, list(yy2[:8])))
