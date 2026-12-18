import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-听筒.md")
s = p.read_text(encoding="utf-8")
add = """

---

# 测试记录 · 听筒输出（自写 App，通信模式）

- 日期：2026-12-18
- 方式：`phone-app`（AudioManager MODE_IN_COMMUNICATION → 听筒）

| 频率 | 单端（触点对地） | 差分（BTL 反相 ×2） | 波形 |
|---|---|---|---|
| 1 kHz | 247 mVpp | ≈ 494 mVpp | 正弦干净 |
| 6 kHz | 252 mVpp | ≈ 504 mVpp | 正弦干净 |

- 1k vs 6k：20·log10(252/247) ≈ **0.17 dB**
- 比 2026-12-09 记录的"满音量差分 ≈ 1 Vpp"低一半（≈0.5 Vpp）
- 含义：M2 前端（增益 0.19–0.21）预期 6 kHz 差分输出 ≈ 96 mVpp（原 120 mVpp 判据按 1 Vpp 输入写的）
"""
if "自写 App" not in s:
    s = s.rstrip() + add
    p.write_text(s, encoding="utf-8")
    print("recorded")
