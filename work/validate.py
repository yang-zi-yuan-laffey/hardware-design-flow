import sys, math, random
sys.path.insert(0, r"D:\大肥鱼工作区\circuit\fan-board\work\sim")
from detector import Detector, DetectorConfig
FS, WIN = 16000, 256

def music(seed, ms=3000):
    random.seed(seed)
    parts=[(random.uniform(200,6000), random.uniform(0.05,0.2), random.uniform(0,6.28)) for _ in range(6)]
    n=FS*ms//1000
    return [sum(a*math.sin(2*math.pi*f*i/FS+p) for f,a,p in parts)+random.uniform(-0.02,0.02) for i in range(n)]

def tone(f, ms, amp):
    n=FS*ms//1000
    return [amp*math.sin(2*math.pi*f*i/FS) for i in range(n)]

def frac(sig, cfg):
    det=Detector(cfg); wins=len(sig)//WIN; hit=0
    seq=[]
    for w in range(wins):
        r=det.classify(sig[w*WIN:(w+1)*WIN])
        if r is not None: hit+=1; seq.append((w,r))
    return hit, wins, seq

cfg=DetectorConfig(amp_threshold=0.006, dominance=0.70, ratio=2.5)
print("=== 音乐干扰：12 个随机种子 ===")
bad=0
for s in range(1,13):
    h,w,seq=frac(music(s), cfg)
    if h: bad+=1; print(f"  seed={s:2d}: {h}/{w} 触发，首个窗口 {seq[0]}")
print(f"误触发种子数: {bad}/12")

print("=== 各音量下的识别率 ===")
for vol,amp in [(1.0,0.0191),(0.7,0.0134),(0.5,0.0096),(0.3,0.0057)]:
    for f in (1000,2000,3000,6000):
        h,w,_=frac(tone(f,300,amp), cfg)
        print(f"  音量{vol*100:.0f}% {f:>4}Hz: {h}/{w}", end="")
    print()

print("=== 底噪（25mVpp / 30mVpp）===")
for a in (0.0025, 0.003):
    random.seed(7)
    sig=[random.uniform(-a,a) for _ in range(FS)]
    h,w,_=frac(sig,cfg)
    print(f"  噪底±{a*5000:.0f}mV: {h}/{w}")
