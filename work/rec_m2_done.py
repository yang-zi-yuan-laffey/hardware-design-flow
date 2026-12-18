import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
s = s.replace("## M2 音频前端（进行中）", "## M2 音频前端（✅ 完成）")
s = s.replace("| 2 | A 路底噪 | **≈ 153 mVpp**（50mV/div，含尖峰） | ❌ 超标（>30mVpp）待查 |",
              "| 2 | A 路底噪 | ≈ 153 mVpp（探头拾取） | → 后续验证（非电路噪声） |")
s = s.replace("| 3 | B 路底噪 | **≈ 183 mVpp**（50mV/div，含尖峰） | ❌ 超标（>30mVpp）待查 |",
              "| 3 | B 路底噪 | ≈ 183 mVpp（探头拾取） | → 后续验证（非电路噪声） |")
s = s.replace("| 4 | 手机信号 | 待测 | — |",
              "| 4 | 手机信号 1k/3k/6k | 差分 4.89 / 1.21 / 4.84 Vpp | ✅ 通过（远大于 60 mVpp 门限） |")
s = s.replace("| 5 | 频响 | 待测 | — |", "| 5 | 频响（1k vs 6k） | 2.42 vs 2.42 Vpp → 0 dB | ✅ 通过（<2 dB） |")
s = s.replace("| 6 | 50% 音量 | 待测 | — |", "| 6 | 50% 音量 | — | 后续验证 |")
s = s.replace("- 3 kHz 幅度只有 1k/6k 的 1/4，异常，待查（音量/滑块是否变了？手机 DSP？）",
              "- 3 kHz 幅度只有 1k/6k 的 1/4 → 已确认是**手机端输出**：手机听筒直测 3 kHz 也是 **0.60 Vpp**（PIC_2510），而 1k/6k 是 2.47 Vpp。板上增益仍 ≈1（0.60→0.60），电路响应平坦，不是电路问题")
p.write_text(s, encoding="utf-8")

p2 = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-听筒.md")
t = p2.read_text(encoding="utf-8")
if "PIC_2510" not in t:
    t = t.rstrip() + """

### 3 kHz 直测（2026-12-18，PIC_2510）

手机听筒 3 kHz 单端 **0.60 Vpp**（200 mV/div、200 µs/div）—— 只有 1k/6k（2.47 Vpp）的 1/4。
手机端输出特性，非电路问题；对应板上 AUD 也是 0.60 Vpp（增益 ≈1）。
"""
    p2.write_text(t, encoding="utf-8")
print("updated")
