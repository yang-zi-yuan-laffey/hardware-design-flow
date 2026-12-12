import sys, math
sys.path.insert(0, r"D:\大肥鱼工作区\circuit\fan-board\work\sim")
from detector import goertzel_power, CANDIDATES_HZ

FS, WIN = 16000, 256
for f in CANDIDATES_HZ:
    k = 0.5 + WIN*f/FS
    # 生成纯音，测 Goertzel 幅度
    amp = 0.1
    sig = [amp*math.sin(2*math.pi*f*i/FS) for i in range(WIN)]
    p = goertzel_power(sig, FS, f)
    meas = math.sqrt(p)*2.0/WIN
    print(f"{f:>5} Hz  k={k:>6.1f}  真实幅度={amp:.3f}  测得={meas:.4f}  比值={meas/amp:.3f}")
