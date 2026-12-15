from PIL import Image
import numpy as np
im = Image.open(r"C:\Users\28065\Desktop\PIC_17.bmp").convert("RGB")
a = np.array(im).astype(int)
ym = (a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)
ym[:25,:]=False; ym[186:,:]=False; ym[:, :30]=False; ym[:, 300:]=False
t=[]
for x in range(30,300):
    yy=np.where(ym[:,x])[0]
    t.append(yy.min() if len(yy) else np.nan)
t=np.array(t,float)
t=t[~np.isnan(t)]
sm=np.convolve(t, np.ones(9)/9, mode="same")
# 找谷（电压最低= y 最大）
thr=(sm.max()+sm.min())/2
inlow=sm>thr
peaks=[]
for i in range(6,len(sm)-6):
    if sm[i]>=sm[i-1] and sm[i]>=sm[i+1] and sm[i]>thr+2:
        if not peaks or i-peaks[-1]>20: peaks.append(i)
print("len",len(sm),"peaks",peaks)
if len(peaks)>1:
    d=np.diff(peaks); print("df",d)
    # 一屏 300px 对应 12 格? 用网格 25px/格: 25px = 200us
    per_div = 25.0
    print("freq per peak-interval: %.0f Hz" % (1e6/(d.mean()/per_div*200)))
