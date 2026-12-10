import math, sys
sys.path.insert(0, ".")
from detector import goertzel_power, CANDIDATES_HZ, Detector, DetectorConfig
FS=8000; WIN=256
seg=[0.5*math.sin(2*math.pi*2000*i/FS) for i in range(WIN)]
pw={f:goertzel_power(seg,FS,f) for f in CANDIDATES_HZ}
tot=sum(pw.values())
best=max(pw,key=pw.get)
print("powers:", {f:round(p,1) for f,p in pw.items()})
print("total:", round(tot,1), "best:", best, "dominance:", round(pw[best]/tot,3))
print("amp est:", round(math.sqrt(pw[best])*2/WIN,4))
d=Detector(DetectorConfig(fs=FS,window=WIN))
for i in range(12):
    s=[0.5*math.sin(2*math.pi*2000*(i*WIN+j)/FS) for j in range(WIN)]
    r=d.feed(s)
    print(i, "streak", d.streak, "last", d.last_freq, "->", r)
