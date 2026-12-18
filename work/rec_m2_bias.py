import pathlib

# --- 1) 听筒记录：修正 App 实测数值 ---
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-听筒.md")
s = p.read_text(encoding="utf-8")
old_tbl = """| 频率 | 单端（触点对地） | 差分（BTL 反相 ×2） | 波形 |
|---|---|---|---|
| 1 kHz | 247 mVpp | ≈ 494 mVpp | 正弦干净 |
| 6 kHz | 252 mVpp | ≈ 504 mVpp | 正弦干净 |"""
new_tbl = """| 频率 | 单端（触点对地） | 差分（BTL 反相 ×2） | 波形 |
|---|---|---|---|
| 1 kHz | **2.47 Vpp** | ≈ **4.94 Vpp** | 正弦干净（PIC_7006） |
| 6 kHz | **2.47 Vpp** | ≈ **4.94 Vpp** | 正弦干净（PIC_7007） |

> 修正：最初读到的 247/252 mVpp 是**探头开关在 10×、示波器设 1×** 造成的 10 倍低读；探头改回 1× 后重测为 2.47 Vpp（1 V/div，约 2.47 格）。"""
if old_tbl in s:
    s = s.replace(old_tbl, new_tbl)
    s = s.replace("- 比 2026-12-09 记录的\"满音量差分 ≈ 1 Vpp\"低一半（≈0.5 Vpp）\n", "")
    s = s.replace("- 含义：M2 前端（增益 0.19–0.21）预期 6 kHz 差分输出 ≈ 96 mVpp（原 120 mVpp 判据按 1 Vpp 输入写的）",
                  "- 含义：M2 前端（增益 0.19–0.21）按 4.94 Vpp 差分输入预期 6 kHz 差分输出 ≈ 0.94 Vpp")
    p.write_text(s, encoding="utf-8")
    print("听筒记录已修正")

# --- 2) 面包板记录：加 M2 段 ---
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
if "## M2" not in s:
    s = s.rstrip() + """

## M2 音频前端（进行中）

条件：可调电源 5.0 V / 限流 50 mA；未接手机。

| # | 项 | 实测 | 判定 |
|---|---|---|---|
| 1 | BIAS 直流 | **2.495 V** | ✅ 通过（2.50 ± 0.05 V） |
| 2 | A 路底噪 | 待测（截图 10 V/div，无法读数） | — |
| 3 | B 路底噪 | 待测 | — |
| 4 | 手机信号 | 待测 | — |
| 5 | 频响 | 待测 | — |
| 6 | 50% 音量 | 待测 | — |

手机听筒输出（已修正）：1 kHz / 6 kHz 单端 **2.47 Vpp**，差分 ≈ **4.94 Vpp**。
"""
    p.write_text(s, encoding="utf-8")
    print("面包板记录已加 M2")
