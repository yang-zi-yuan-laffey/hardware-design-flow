import pathlib, re
p = pathlib.Path("detector.py")
s = p.read_text(encoding="utf-8")
s = s.replace("fs: int = 8000", "fs: int = 16000")
s = s.replace("window: int = 256            # 32 ms", "window: int = 256            # 16 ms @16k")
s = s.replace("hold_windows: int = 6        # 连续命中多少次才算确认（6×32ms ≈ 192ms）",
              "hold_windows: int = 13       # 连续命中次数（13×16ms ≈ 208ms）")
s = s.replace("dominance: float = 0.45", "dominance: float = 0.35")
p.write_text(s, encoding="utf-8")

t = pathlib.Path("test_sim.py")
u = t.read_text(encoding="utf-8")
u = u.replace("FS = 8000", "FS = 16000")
u = u.replace("WIN = 256                      # 32 ms", "WIN = 256                      # 16 ms @16k")
t.write_text(u, encoding="utf-8")
print("patched")
