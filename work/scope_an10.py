from PIL import Image
import numpy as np
im = Image.open(r"C:\Users\28065\Desktop\PIC_7545.bmp").convert("RGB")
a = np.array(im).astype(int)
for nm,m in (("CH1",(a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)),
             ("CH2",(a[:,:,2]>150)&(a[:,:,1]>80)&(a[:,:,0]<120))):
    w=m.copy(); w[:25,:]=False; w[186:,:]=False; w[:, :30]=False; w[:, 300:]=False
    ys,xs=np.where(w)
    print(nm, "y", ys.min(), ys.max(), "span %.2f div" % ((ys.max()-ys.min())/20.25))
    # column-wise top/bottom
    col_top=[]; col_bot=[]
    for x in range(30,300):
        yy=np.where(w[:,x])[0]
        if len(yy):
            col_top.append(yy.min()); col_bot.append(yy.max())
    ct=np.array(col_top); cb=np.array(col_bot)
    # 检测上升/下降沿的 x
    # top plateau ~ min(ct), bottom ~ max(cb)
    top=np.percentile(ct,2); bot=np.percentile(cb,98)
    print("   top y=%.0f bottom y=%.0f (%.2f div height)"%(top,bot,(bot-top)/20.25))
    # 找周期：由底部到顶部的跳变或顶部→底部
    thr=(top+bot)/2
    rises=[]; falls=[]
    for i in range(1,len(ct)):
        if ct[i]<thr<=ct[i-1]: rises.append(i+30)
        if ct[i]>thr>=ct[i-1]: falls.append(i+30)
    print("   rises x:", rises[:12])
    print("   falls x:", falls[:12])
    if len(rises)>2:
        d=np.diff(rises); print("   rise interval mean %.1f px -> %.1f us"%(d.mean(), d.mean()/25.0*200))
