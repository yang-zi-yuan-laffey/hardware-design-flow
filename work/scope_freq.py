from PIL import Image
import numpy as np
im = Image.open(r"C:\Users\28065\Desktop\PIC_17.bmp").convert("RGB")
a = np.array(im).astype(int)
ym = (a[:,:,0]>150)&(a[:,:,1]>150)&(a[:,:,2]<100)
ym[:25,:]=False; ym[186:,:]=False; ym[:, :30]=False; ym[:, 300:]=False
tops=[]
for x in range(30,300):
    yy=np.where(ym[:,x])[0]
    tops.append(yy.min() if len(yy) else np.nan)
tops=np.array(tops,float)
# 平滑后找峰
k=5
sm=np.convolve(tops, np.ones(k)/k, mode="same")
peaks=[]
for i in range(3,len(sm)-3):
    if not np.isnan(sm[i]) and sm[i]<=sm[i-1] and sm[i]<=sm[i+1] and sm[i]<np.nanmin(sm)-1:
        if not peaks or i-peaks[-1]>15: peaks.append(i)
print("peaks(px):", peaks)
if len(peaks)>1:
    d=np.diff(peaks); print("period px:", d, "avg", d.mean())
    # 10 div = 301 px -> 200us/div -> 301px=2000us
    print("freq ~ %.2f kHz" % (1e6/(d.mean()/301*2000)))
# PIC_18 CH2
im2 = Image.open(r"C:\Users\28065\Desktop\PIC_18.bmp").convert("RGB")
b = np.array(im2).astype(int)
bm = (b[:,:,2]>150)&(b[:,:,1]>80)&(b[:,:,0]<120)
bm[:25,:]=False; bm[186:,:]=False; bm[:, :30]=False; bm[:, 300:]=False
mid=[]
for x in range(30,300):
    yy=np.where(bm[:,x])[0]
    mid.append(yy.mean() if len(yy) else np.nan)
mid=np.array(mid)
print("PIC_18 CH2 ripple: min %.1f max %.1f span %.1f px = %.1f mV (200mV/div, 20.25px/div)"%(np.nanmin(mid),np.nanmax(mid),np.nanmax(mid)-np.nanmin(mid),(np.nanmax(mid)-np.nanmin(mid))/20.25*200))
