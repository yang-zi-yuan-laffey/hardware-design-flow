import sys, math, random
sys.path.insert(0, r"D:\大肥鱼工作区\circuit\fan-board\work\sim")
from detector import Detector, DetectorConfig
FS, WIN = 16000, 256
SCAL = 1/0.639   # 扇贝损失补偿

def rms(x): return math.sqrt(sum(v*v for v in x)/len(x))

def music(seed, target_rms, ms=3000):
    random.seed(seed)
    parts=[(random.uniform(200,6000), random.uniform(0.05,0.2), random.uniform(0,6.28)) for _ in range(6)]
    n=FS*ms//1000
    raw=[sum(a*math.sin(2*math.pi*f*i/FS+p) for f,a,p in parts) for i in range(n)]
    k=target_rms/rms(raw)
    return [v*k+random.uniform(-0.003,0.003) for v in raw]

def tone(f, ms, amp):
    n=FS*ms//1000
    return [amp*math.sin(2*math.pi*f*i/FS) for i in range(n)]

def maxrun(sig, cfg):
    """返回最长连续命中窗口数"""
    det=Detector(cfg); w=len(sig)//WIN
    best=cur=0
    for i in range(w):
        if det.classify(sig[i*WIN:(i+1)*WIN]) is not None:
            cur+=1; best=max(best,cur)
        else: cur=0
    return best, w

CMD=0.0191            # 满音量差分幅度
level=tone_rms=CMD/math.sqrt(2)
print(f"{'阈值(补偿后)':<14}{'命令最长连击':<14}{'音乐最长连击(12种子)':<22}{'底噪':<8}")
for th in (0.004,0.006,0.008,0.010,0.012):
    cfg=DetectorConfig(amp_threshold=th, dominance=0.55, ratio=2.5)
    # 命令：补偿后测得的幅度 = 真实幅度，故阈值直接比较
    b6,w6=maxrun(tone(6000,300,CMD),cfg)
    worstm=0
    for s in range(1,13):
        bm,_=maxrun(music(s,level),cfg)
        worstm=max(worstm,bm)
    random.seed(7)
    nz=[random.uniform(-0.0015,0.0015) for _ in range(FS)]
    bn,_=maxrun(nz,cfg)
    print(f"{th:<14}{b6}/{w6}{'':<10}{worstm}/187{'':<16}{bn}/62")
print()
print("解码器要求连续窗口数：命令 ≈ 200ms/16ms = 12 个；心跳 ≈ 100ms/16ms = 6 个")
