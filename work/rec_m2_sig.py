import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
if "手机信号 1k" not in s:
    s = s.rstrip() + """

### M2 手机信号（2026-12-18）

CH2 示波器里探头衰减设成了 10×（显示档位是 CH1 的 10 倍），下表的 CH2 已按 ÷10 折算。

| 频率 | CH1 AUD_A | CH2 AUD_B（折算） | 差分 = A+B |
|---|---|---|---|
| 1 kHz | 2.42 Vpp | 2.47 Vpp | ≈ 4.89 Vpp |
| 3 kHz | 0.60 Vpp | 0.61 Vpp | ≈ 1.21 Vpp |
| 6 kHz | 2.42 Vpp | 2.42 Vpp | ≈ 4.84 Vpp |

- 实测增益 ≈ 1（2.42/2.47），**不是**仿真假设的 0.2（原假设源阻抗 40kΩ，实测手机放音时源阻抗很低）
- 3 kHz 幅度只有 1k/6k 的 1/4，异常，待查（音量/滑块是否变了？手机 DSP？）
"""
    p.write_text(s, encoding="utf-8")
    print("recorded")
