import pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board")

p = base / "接口.md"
s = p.read_text(encoding="utf-8")
s = s.replace("- 版本：v1.1（2026-12-10 增加心跳与版本握手；v1.0 备份见 git）",
              "- 版本：v1.2（2026-12-10 仿真修正采样参数；v1.0/v1.1 备份见 git）")
s = s.replace("| 采样率 | 8 kHz |", "| 采样率 | **16 kHz** |")
s = s.replace("| 检测窗口 | 1024 点（128 ms） |", "| 检测窗口 | **256 点（16 ms）** |")
s = s.replace("| 频率分辨率 | 7.8 Hz |", "| 频率分辨率 | 62.5 Hz |")
s = s.replace("| 有效判定 | 同一频率连续 ≥200 ms |",
              "| 有效判定 | 命令：同一频率连续 ≥200 ms；心跳：≥100 ms |")
s = s.replace("| 频率容差 | 峰值允许落在 ±2 个频点内（±16 Hz） |",
              "| 频率容差 | 峰值允许落在 ±2 个频点内（±125 Hz） |")
s = s.replace("**兜底**", "> **为什么是 16 kHz**：8 kHz 采样时，2 kHz 与 6 kHz 互为镜像（Nyquist 4 kHz），\n> 仿真验证会互相误判，心跳与低档指令无法区分。升到 16 kHz 后 Nyquist 8 kHz，6 kHz 可直接检测。\n\n**兜底**")
p.write_text(s, encoding="utf-8")

q = base / "手机端接口说明.md"
t = q.read_text(encoding="utf-8")
t = t.replace("| 采样率 | 44.1 kHz 或 48 kHz | 板子采样 8 kHz，任意标准率均可 |",
              "| 采样率 | 44.1 kHz 或 48 kHz | 板子内部 16 kHz 重采样，任意标准率均可 |")
t = t.replace("| 频率误差 | ≤ ±1% | 板子频率分辨率 7.8 Hz，容差 ±16 Hz |",
              "| 频率误差 | ≤ ±1% | 板子频率分辨率 62.5 Hz，容差 ±125 Hz |")
q.write_text(t, encoding="utf-8")
print("updated")
