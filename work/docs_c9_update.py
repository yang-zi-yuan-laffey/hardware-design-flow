import pathlib
root = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board")

# 网表
p = root / "网表.md"; s = p.read_text(encoding="utf-8")
s = s.replace("- 版本：v2.0（2026-12-12 按实际原理图重写：补连接器、修 D1、C9 改 100 nF、EP 接地）",
              "- 版本：v2.1（2026-12-19 C9 100 nF → 10 µF，按面包板实测；原 v2.0：补连接器、修 D1、C9 改 100 nF、EP 接地）")
s = s.replace("| **C9 = 100 nF，跨 V5–FAN_M** | 作吸收尖峰用；**不能用 10 µF**——10 µF 会把 20 kHz 斩波抹平，三档调速失效（RC 时间常数 0.5 ms ≫ 25 µs） |",
              "| **C9 = 10 µF，跨 V5–FAN_M** | 风扇电压平滑（把 20 kHz PWM 平均成直流）。面包板实测：100 nF 时 50% 占空比不转；10 µF 后能转，但 50% 转速≈100%（SB-18：低档待 MCU 阶段测 <50% 占空比）|")
s = s.replace("| 2026-12-14 | J1–J4 改 PCB 焊盘，不进 BOM；BOM 33→29 件、19→16 料号、¥9.59→¥3.19 |",
              "| 2026-12-14 | J1–J4 改 PCB 焊盘，不进 BOM；BOM 33→29 件、19→16 料号、¥9.59→¥3.19 |\n| 2026-12-19 | C9 100 nF → 10 µF（面包板实测 100 nF 时 50% 不转；10 µF 能转；SB-18 低档待 MCU 阶段）|")
p.write_text(s, encoding="utf-8")

# 需求
p = root / "需求.md"; s = p.read_text(encoding="utf-8")
s = s.replace("| FR-002 | 三档：停 / 低(50%) / 高(100%)，由**频率命令**决定 | 依次播 1/2/3 kHz，串口打印对应档位 | 待定 |",
              "| FR-002 | 三档：停 / 低(50%) / 高(100%)，由**频率命令**决定（⚠ 低档 50% 待 MCU 阶段验证，SB-18；不行退两档） | 依次播 1/2/3 kHz，串口打印对应档位 | 待定 |")
p.write_text(s, encoding="utf-8")

# 接口
p = root / "接口.md"; s = p.read_text(encoding="utf-8")
s = s.replace("| 占空比 | 0% / 50% / 100% | 三档 |",
              "| 占空比 | 0% / 50% / 100% | 三档（⚠ 低 50% 待验证：面包板实测 50% + 10µF ≈ 满速，SB-18）|")
p.write_text(s, encoding="utf-8")

# 仿真报告 后记
p = root / "work/仿真报告.md"; s = p.read_text(encoding="utf-8")
if "## 7. 后记" not in s:
    s = s.rstrip() + """

## 7. 后记（2026-12-19 面包板实测）

- **C9 由 100 nF 改为 10 µF**：100 nF 时 50% 占空比不转（4 mA）；10 µF 后能转（73 mA），但 50% 转速≈100%（80 mA）。低档 50% 待 MCU 阶段测 <50% 占空比（SB-18）
- **音频前端实测增益 ≈1**（原仿真按源阻抗 40 kΩ 得 0.2）；满音量单端 2.47 Vpp、差分 ≈4.9 Vpp（原 1 Vpp）
"""
    p.write_text(s, encoding="utf-8")
print("md done")
