import sys, math, pathlib
sys.path.insert(0, r"D:\大肥鱼工作区\circuit\fan-board\work\sim")
from detector import goertzel_power, CANDIDATES_HZ, Detector, DetectorConfig
import inspect
src = inspect.getsource(sys.modules['detector'])
# 找 music_like
i = src.find("def music_like")
print(src[i:i+400] if i>=0 else "music_like 不在 detector.py")
