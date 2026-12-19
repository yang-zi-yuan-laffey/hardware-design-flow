import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\搁置方案.md")
s = p.read_text(encoding="utf-8")
anchor = "- **受影响的分支**：SB-08（两档退化）、C9 容值、PWM 频率"
add = anchor + """

**2026-12-19 面包板实测**

| 条件 | 结果 |
|---|---|
| 100%（栅极直接 5V） | 80 mA，满速 |
| 2.5 V 直流直供 | **明显更慢，48 mA**（风扇本身能降速） |
| C9=100nF，20 kHz / 3.3 kHz 50% | 不转，4 mA |
| C9=10µF，16 kHz 50% | 转 73 mA，但**转速≈100%**（10µF 是峰值保持，电压 3.1–5 V） |
| C9=10µF，138 Hz 50% | 转，**仍≈满速** |

- 结论：**50% 占空比没有把转速降下来**。低于 50% 的占空比待 MCU 阶段测（555 标准接法只能 >50%，要 <50% 需在 R2 上并二极管；板子 MCU 可输出任意占空比）
- 待定：三档是否成立；若 <50% 也不降速 → 退两档（改 需求 FR-002）"""
if "2026-12-19 面包板实测" not in s:
    s = s.replace(anchor, add)
    p.write_text(s, encoding="utf-8")

p2 = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
t = p2.read_text(encoding="utf-8")
if "138 Hz" not in t:
    t = t.rstrip() + """

- C9=10µF、16 kHz 50%：转，73 mA —— **转速≈100%（80 mA）**
- C9=10µF、C1=1µF（≈138 Hz）50%：转，**仍≈满速**
- 2.5 V 直流直供：**明显更慢，48 mA**（说明风扇本身能降速）
- → 50% 占空比未降速；<50% 占空比待 MCU 阶段测（555 标准接法占空比 = (R1+R2)/(R1+2R2) = 54.8%，只能 >50%）
"""
    p2.write_text(t, encoding="utf-8")
print("updated")
