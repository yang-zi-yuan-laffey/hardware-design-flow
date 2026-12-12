import sys, math, random
sys.path.insert(0, r"D:\大肥鱼工作区\circuit\fan-board\work\sim")
from detector import Detector, DetectorConfig
FS, WIN = 16000, 256

def rms(x): return math.sqrt(sum(v*v for v in x)/len(x))

def music_at_rms(seed, target_rms, ms=3000):
    """把音乐信号缩放到指定 RMS，模拟同音量"""
    random.seed(seed)
    parts=[(random.uniform(200,6000), random.uniform(0.05,0.2), random.uniform(0,6.28)) for _ in range(6)]
    n=FS*ms//1000
    raw=[sum(a*math.sin(2*math.pi*f*i/FS+p) for f,a,p in parts) for i in range(n)]
    k=target_rms/rms(raw)
    noise=random.uniform(-0.003,0.003)
    return [v*k+random.uniform(-0.003,0.003) for v in raw]

def tone_rms(amp):  # 正弦 RMS = amp/√2
    return amp/math.sqrt(2)

def frac(sig, cfg):
    det=Detector(cfg); w=len(sig)//WIN; h=0
    for i in range(w):
        if det.classify(sig[i*WIN:(i+1)*WIN]) is not None: h+=1
    return h,w

def tone(f, ms, amp):
    n=FS*ms//1000
    return [amp*math.sin(2*math.pi*f*i/FS) for i in range(n)]

CMD_AMP = 0.0191            # 满音量 6kHz 差分
level = tone_rms(CMD_AMP)
print(f"命令信号 RMS = {level:.4f}")
print()
print(f"{'阈值':<8}{'命令 6kHz':<12}{'命令 1kHz':<12}{'音乐(12种子最大)':<18}{'底噪':<10}")
for th in (0.004, 0.006, 0.008, 0.010, 0.012, 0.016, 0.020):
    cfg = DetectorConfig(amp_threshold=th, dominance=0.55, ratio=2.5)
    h6,_ = frac(tone(6000,300,CMD_AMP), cfg)
    h1,_ = frac(tone(1000,300,CMD_AMP), cfg)
    worst = 0
    for s in range(1,13):
        h,_ = frac(music_at_rms(s, level), cfg)
        worst = max(worst, h)
    random.seed(7)
    nz=[random.uniform(-0.0015,0.0015) for _ in range(FS)]
    hn,_ = frac(nz, cfg)
    print(f"{th:<8}{h6}/18{'':<8}{h1}/18{'':<8}{worst}/187{'':<12}{hn}/62")
