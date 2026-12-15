from PIL import Image
import numpy as np
for n in ["PIC_5177","PIC_5178"]:
    im = Image.open(rf"C:\Users\28065\Desktop\{n}.bmp").convert("RGB")
    a = np.array(im).astype(int)
    # 网格：灰色像素（R≈G≈B，亮度 40-120），统计列/行
    g = (abs(a[:,:,0]-a[:,:,1])<12)&(abs(a[:,:,1]-a[:,:,2])<12)&(a[:,:,0]>35)&(a[:,:,0]<130)
    colcount = g[35:185].sum(axis=0)
    rowcount = g[:, 15:305].sum(axis=1)
    # 找峰值列
    cols = [x for x in range(2,318) if colcount[x]>25]
    rows = [y for y in range(2,238) if rowcount[y]>120]
    print("==", n)
    print("grid cols:", cols[:40])
    print("grid rows:", rows[:40])
    # 波形黄色（只取绘图区）
    ym = (a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)
    ym[:35,:]=False; ym[190:,:]=False; ym[:, :12]=False; ym[:, 312:]=False
    ys,xs = np.where(ym)
    print("wave y min/max:", ys.min(), ys.max(), "span px:", ys.max()-ys.min())
