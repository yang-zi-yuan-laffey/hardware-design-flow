import sys, math, random
sys.path.insert(0, r"D:\大肥鱼工作区\circuit\fan-board\work\sim")
from detector import Detector, DetectorConfig, CANDIDATES_HZ, goertzel_power

FS, WIN = 16000, 256

def tone(freq, ms, amp):
    n = FS*ms//1000
    return [amp*math.sin(2*math.pi*freq*i/FS) for i in range(n)]

def music(seed):
    random.seed(seed)
    parts = [(random.uniform(200,6000), random.uniform(0.05,0.2), random.uniform(0,6.28)) for _ in range(6)]
    n = FS*3
    return [sum(a*math.sin(2*math.pi*f*i/FS+p) for f,a,p in parts) + random.uniform(-0.02,0.02) for i in range(n)]

def detect_fraction(samples, cfg):
    """返回被判为任一候选频率的窗口比例"""
    det = Detector(cfg)
    wins = len(samples)//WIN
    hit = 0
    for w in range(wins):
        seg = samples[w*WIN:(w+1)*WIN]
        if det.classify(seg) is not None: hit += 1
    return hit, wins

# 真实信号：满音量 6kHz 差分幅度 0.0191；五成音量 0.0096
cases = {
  "音乐干扰(seed=1)": music(1),
  "音乐干扰(seed=2)": music(2),
  "6kHz 满音量": tone(6000, 300, 0.0191),
  "6kHz 五成":   tone(6000, 300, 0.0096),
  "1kHz 满音量": tone(1000, 300, 0.0191),
  "底噪 25mVpp": [random.uniform(-0.0025,0.0025) for _ in range(FS*300//1000)],
}
random.seed(99)
print(f"{'配置':<28}", " | ".join(f"{k:<12}" for k in cases))
for amp_th in (0.006, 0.010, 0.012, 0.020):
    for dom in (0.35, 0.55, 0.70):
        cfg = DetectorConfig(amp_threshold=amp_th, dominance=dom, ratio=2.5)
        row = []
        for name, sig in cases.items():
            h, w = detect_fraction(sig, cfg)
            row.append(f"{h}/{w}")
        print(f"amp={amp_th:<5} dom={dom:<4} ratio=2.5 ", " | ".join(f"{r:<12}" for r in row))
