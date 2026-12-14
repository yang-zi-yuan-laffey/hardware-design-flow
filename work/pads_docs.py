import pathlib
root = pathlib.Path(r"D:\大肥鱼工作区\circuit")
base = root/"fan-board"

# ---------- 接口.md ----------
p = base/"接口.md"; s = p.read_text(encoding="utf-8")
old = """## 2. 连接器定义

| 连接器 | 焊盘数 | 定义 | 说明 |
|---|---|---|---|
| J1 听筒 | 2 | A / B | 飞线到听筒触点，**任一端不得接板地** |
| J2 电池 | 2 | VBAT / GND | 从主板电池座取电，经 P-MOS + PTC |
| J3 风扇 | 3 | FAN_5V / **FAN_RET** / TACH | 风扇低边斩波，负极接 MOSFET 漏极，**不接公共地**；TACH 留焊盘 |
| J4 调试 | 5 | **VBAT_IN** / GND / SWIO / TX / RX | 调试时由 WCH-Link 供 3.3–5 V；**接入时禁止同时接电池** |

> J4 标 `VBAT_IN` 而不是 `3V3_IN`：板上没有 3.3 V 轨，调试电源直接进电池轨，经升压供电给 MCU。"""
new = """## 2. 连接方式（PCB 焊盘，不装连接器）

自 2026-12-14 起，四组接口**全部改用 PCB 焊盘**，直接焊漆包线/飞线，不使用 XH 连接器（板框只有 12×15 mm，装不下）。

| 组 | 焊盘数 | 定义 | 说明 |
|---|---|---|---|
| J1 听筒 | 2 | A / B | 飞线到听筒触点，**任一端不得接板地** |
| J2 电池 | 2 | VBAT / GND | 从主板电池座取电，经 P-MOS + PTC |
| J3 风扇 | 3 | FAN_5V / **FAN_RET** / TACH | 风扇低边斩波，负极接 MOSFET 漏极，**不接公共地**；TACH 留焊盘 |
| J4 调试 | 4 | GND / SWIO / TX / RX | 调试时由 WCH-Link 供 3.3–5 V；**接入时禁止同时接电池**；供电从 J2 接 |

> 原理图里的 J1–J4 仍是连接器符号，只为提供网络接点；**封装在 PCB 阶段改为焊盘**，不进 BOM、不采购。
> J4 原第 1 脚（VBAT_IN）已断开——调试电源与电池同时接入会倒灌。板上没有 3.3 V 轨，调试时由 J2 接入 3.3 V。"""
assert old in s
s = s.replace(old, new)
s = s.replace("- 版本：v1.6（2026-12-13：仿真后门限由 100 mV 降至 60 mV）",
              "- 版本：v1.7（2026-12-14：连接器改 PCB 焊盘）")
p.write_text(s, encoding="utf-8")

# ---------- 网表.md ----------
p = base/"网表.md"; s = p.read_text(encoding="utf-8")
old3 = """| 连接器 | 型号 | 脚位 | 接什么 |
|---|---|---|---|
| J1 | XH2.54-2P | 1 / 2 | SPK_A / SPK_B（听筒触点） |
| J2 | XH2.54-2P | 1 / 2 | VBAT / GND（电池） |
| J3 | XH2.54-3P | 1 / 2 / 3 | V5 / FAN_M / TACH（TACH 空） |
| J4 | XH2.54-5P | 1=空 / 2–5 | 2=GND, 3=SWIO, 4=TX, 5=RX；**第 1 脚不接**，调试供电请接 J2 |

> 连接器的固定脚（J1/J2 的 3、4；J3 的 4、5）不接网络。
> **J4.1 刻意不接**：原设计直接并在 VBAT，调试时 5 V 会倒灌电池，已断开。调试供电改从 J2 接入。"""
new3 = """| 组 | 焊盘数 | 脚位 | 接什么 |
|---|---|---|---|
| J1 | 2 | 1 / 2 | SPK_A / SPK_B（听筒触点） |
| J2 | 2 | 1 / 2 | VBAT / GND（电池） |
| J3 | 3 | 1 / 2 / 3 | V5 / FAN_M / TACH（TACH 空） |
| J4 | 4 | GND / SWIO / TX / RX | 调试（原第 1 脚 VBAT_IN 已删） |

> **全部为 PCB 焊盘，不装连接器**（2026-12-14 决定，见 SB-19）。原理图里保留连接器符号只为网络接点，封装在 PCB 阶段替换为焊盘。
> **J4 的 VBAT_IN 已断开**：原设计直接并在 VBAT，调试时 5 V 会倒灌电池。调试供电改从 J2 接入。"""
assert old3 in s
s = s.replace(old3, new3)
s = s.replace("| J1.3/4、J2.3/4、J3.4/5 | 连接器固定脚 |",
              "| J1.3/4、J2.3/4、J3.4/5 | 连接器符号的固定脚，改焊盘后不存在 |")
s = s.replace("| J4.1 | 刻意断开，避免调试电源倒灌电池 |",
              "| J4.1 | 刻意断开（防倒灌），改焊盘后不存在 |")
s = s.replace("| 2026-12-12 | 补 J1–J4；D1 由 BAT54（1=A/2=NC/3=K，误接 NC）改为 B5819W（1=K/2=A）；C9 由 10 µF 改 100 nF；U1.21 EP 接地；**J4.1 断开**（防倒灌） |",
              "| 2026-12-12 | 补 J1–J4；D1 由 BAT54（1=A/2=NC/3=K，误接 NC）改为 B5819W（1=K/2=A）；C9 由 10 µF 改 100 nF；U1.21 EP 接地；**J4.1 断开**（防倒灌） |\n| 2026-12-14 | J1–J4 改 PCB 焊盘，不进 BOM；BOM 33→29 件、19→16 料号、¥9.59→¥3.19 |")
p.write_text(s, encoding="utf-8")

# ---------- 搁置方案.md：SB-19 结案 ----------
p = base/"搁置方案.md"; s = p.read_text(encoding="utf-8")
s = s.replace("### SB-19 · 连接器改焊盘 / 1.25 mm（板框冲突）",
              "### SB-19 · 连接器改焊盘 / 1.25 mm（板框冲突）——**已决：改焊盘（2026-12-14）**")
s = s.replace("- **捡回来的条件**：进入 PCB 布局前必须解决，否则 FR-006 不成立",
              "- **决定（2026-12-14）**：用户选择**焊盘**方案。BOM 删除 J1–J4，33→29 件、19→16 料号、¥9.59→¥3.19；原理图符号保留作网络接点，PCB 阶段换焊盘封装")
p.write_text(s, encoding="utf-8")

# ---------- 面包板计划：器材更新 ----------
p = base/"work/面包板测试计划.md"; s = p.read_text(encoding="utf-8")
s = s.replace("| N-MOS | AO3400A（SOT-23 需转接板）或 IRLZ44N（直插） | |",
              "| N-MOS | **AO3400A**（SOT-23，用自制转接板）——不需要 IRLZ44N | |")
s = s.replace("| 肖特基 | B5819W 或 1N5819（直插） | 续流 |",
              "| 肖特基 | **B5819W**（板上就用它，SOD-123 也可焊到转接板）——不需要 1N5819 | 续流 |")
p.write_text(s, encoding="utf-8")

# ---------- state.yaml ----------
p = base/"state.yaml"; s = p.read_text(encoding="utf-8")
s = s.replace("  - 元件数：33（含 4 个连接器），BOM 估算 9.59 元",
              "  - 元件数：29（连接器改焊盘，不计入 BOM），BOM 估算 3.19 元")
p.write_text(s, encoding="utf-8")
print("docs updated")
