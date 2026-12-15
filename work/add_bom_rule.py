import pathlib

# --- 1) 电路图：F1 标注替代方案 ---
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\bench_m1m3_svg.py")
s = p.read_text(encoding="utf-8")
old = '    s.text(212, y - 20, "F1 PTC 0.5A", size=12)'
new = '''    s.text(212, y - 20, "F1 PTC 0.5A", size=12)
    s.text(212, y + 30, "没有 → 跳线短接", size=10, fill=RED)'''
if old in s and "没有 → 跳线短接" not in s:
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print("电路图 F1 标注已更新")

# --- 2) 面包板接线图：F1 标注 ---
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM1_breadboard_svg.py")
s = p.read_text(encoding="utf-8")
old = '    s.text(C(7) + 8, 175, "F1 PTC（或跳线）", size=11, fill="#e67e22", anchor="start")'
new = '    s.text(C(7) + 8, 175, "F1 PTC / 没有→跳线短接", size=11, fill="#e67e22", anchor="start")'
if old in s:
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print("接线图 F1 标注已更新")

# --- 3) 计划文档：更新 F1 说明 ---
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\面包板测试计划.md")
s = p.read_text(encoding="utf-8")
s = s.replace("| F1 | PTC 0.5A（面包板可用 1N5819/导线短接代） |",
              "| F1 | PTC 0.5A；**没有 → 用跳线短接**（PTC 只做保护，不影响功能验证） |")
if "元器件清单" not in s:
    s = s.replace("## M1 电源模块", """## M1 电源模块

**元器件清单**

| 位号 | 器件 | 规格 | 数量 | 备注 |
|---|---|---|---|---|
| 模块 | 升压模块 | 3.7V → 5V 档（短接 A-B） | 1 | 已有 |
| Q1 | AO3401A | P-MOS，SOT-23 + 转接板 | 1 | 没有可用其他 P-MOS；也可先跳过该项 |
| R1 | 100kΩ | 直插 | 1 | 有 |
| C1 | 10µF | ≥10V | 1 | 有 |
| C2 | 10µF | ≥10V | 1 | 有 |
| C3 | 1µF | ≥16V | 1 | 有 |
| C10 | 100nF | | 1 | 有 |
| F1 | PTC 0.5A 6V | 0603 | 1 | **没有 → 跳线短接** |
| 负载 | 50Ω 电阻 或 风扇 | | 1 | 没有 50Ω 就用风扇（0.08–0.1A） |
| 电源 | 可调电源 3.7V，限流 100mA | | 1 | |
| 仪器 | 万用表、示波器 | | | |
| 其他 | 面包板、跳线 | | | |""")
p.write_text(s, encoding="utf-8")
print("计划文档 M1 元器件清单已加")

# --- 4) SKILL 规则：测试前先给元器件清单 ---
for pth in [r"D:\大肥鱼工作区\circuit\SKILL.md",
            r"C:\Users\28065\.dsh\skills\hardware-design-flow\SKILL.md"]:
    p = pathlib.Path(pth); s = p.read_text(encoding="utf-8")
    old = "- **涉及测试时，电路图 + 接线图必须一起给，并附测试项**，不要只给其中一张，也别让用户拼着看"
    new = ("- **涉及测试时，按顺序给齐：①元器件清单（位号/规格/数量）→ ②电路图 → ③接线图 → ④测试项**；"
           "不要只给其中一张，也别让用户拼着看\n"
           "- 用户没有的元件，**清单里要写明替代做法**（如 PTC → 跳线短接），并在图上对应位置标注")
    if old in s:
        s = s.replace(old, new)
        p.write_text(s, encoding="utf-8")
        print("SKILL 规则已更新:", pth)
