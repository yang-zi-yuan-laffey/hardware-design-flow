import pathlib

# ---- 1) 作图标准：加“电容标极性” ----
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\references\作图标准.md")
s = p.read_text(encoding="utf-8")
if "电容标极性" not in s:
    anchor = "- **文字不能被挡**：标签不能压在元件、导线、电容极板上（电容 `cap_h` 的位号/值要放在极板上方，留足间隙）"
    add = anchor + "\n- **电容要标正负极**：图上的每个电容都要有极性标识——有极性电容（电解/钽）标 `+` / `−`（电路图：电位高的一端为 `+`；接线图：标在正极脚上）；无极性陶瓷电容标「无极性」"
    s = s.replace(anchor, add)
    s = s.replace("- [ ] 标签没压住导线/元件/极板",
                  "- [ ] 标签没压住导线/元件/极板\n- [ ] 电容标了极性（+ / − 或「无极性」）")
    p.write_text(s, encoding="utf-8")
    print("绘图标准已加")

# ---- 2) SKILL.md：作图约定补一行 + 装到 skill ----
for pth in [r"D:\大肥鱼工作区\circuit\SKILL.md",
            r"C:\Users\28065\.dsh\skills\hardware-design-flow\SKILL.md"]:
    p = pathlib.Path(pth); s = p.read_text(encoding="utf-8")
    anchor = "- **接线图配色**：电源轨引出线用红（正极）/ 黑（GND）；元件之间的连线用其他颜色（如 VIN 蓝、V5 绿）；**不用虚线**（没有语义）；线尽量横平竖直，避免交叉"
    if "电容要标正负极" not in s:
        s = s.replace(anchor, anchor + "\n- **电容要标正负极**：极性电容标 `+` / `−`（高电位端为 `+`）；陶瓷无极性标「无极性」")
        p.write_text(s, encoding="utf-8")
        print("SKILL updated:", pth)

# ---- 3) M2 电路图加极性 ----
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\bench_a_svg.py")
s = p.read_text(encoding="utf-8")

def helper():
    return '''

def _pol(s, x, y1, y2, plus_top=True, side="right"):
    """在电容旁标 + / −（极性电容的朝向）"""
    tx = x + 20 if side == "right" else x - 20
    a, b = ("+", "−") if plus_top else ("−", "+")
    s.text(tx, (y1 + y2) / 2 - 8, a, size=13, fill=INK, weight="700")
    s.text(tx, (y1 + y2) / 2 + 14, b, size=13, fill=INK, weight="700")
'''
if "_pol(" not in s:
    s = s.replace("\n\n# ======================================================================\n# 图 1：电路图", helper() + "\n\n# ======================================================================\n# 图 1：电路图")

# 电路图：C6 (168, 232..306) +top；C4 (300..420) +right；C5 (640..760) +right；C7/C8 +top
s = s.replace('    cap_v(s, 168, y_bias, 306, "C6", "100nF", side="left")',
              '    cap_v(s, 168, y_bias, 306, "C6", "100nF", side="left")\n    _pol(s, 168, y_bias, 306, plus_top=True)')
s = s.replace('    cap_h(s, 300, 420, y, "C4", "1µF")',
              '    cap_h(s, 300, 420, y, "C4", "1µF")\n    s.text(374, 418, "+", size=13, fill=INK, weight="700")\n    s.text(346, 418, "−", size=13, fill=INK, weight="700")')
s = s.replace('    cap_v(s, 420, y, 500, "C7", "1nF", side="right")',
              '    cap_v(s, 420, y, 500, "C7", "1nF", side="right")\n    _pol(s, 420, y, 500, plus_top=True, side="left")')
s = s.replace('    cap_h(s, 640, 760, y, "C5", "1µF")',
              '    cap_h(s, 640, 760, y, "C5", "1µF")\n    s.text(714, 418, "+", size=13, fill=INK, weight="700")\n    s.text(686, 418, "−", size=13, fill=INK, weight="700")')
s = s.replace('    cap_v(s, 760, y, 500, "C8", "1nF", side="right")',
              '    cap_v(s, 760, y, 500, "C8", "1nF", side="right")\n    _pol(s, 760, y, 500, plus_top=True, side="left")')

# 面包板图：C4/C5 横向 +在右；C7/C8 横向 +在右；C6 纵向 +在上
s = s.replace('    comp(C(7), C(9), rows[1], "C4 1µF")',
              '    comp(C(7), C(9), rows[1], "C4 1µF")\n    s.text(395, 250, "+", size=13, fill=INK, weight="700")\n    s.text(335, 250, "−", size=13, fill=INK, weight="700")')
s = s.replace('    comp(C(9), C(11), rows[2], "C7 1nF")',
              '    comp(C(9), C(11), rows[2], "C7 1nF")\n    s.text(475, 285, "+", size=13, fill=INK, weight="700")\n    s.text(415, 285, "−", size=13, fill=INK, weight="700")')
s = s.replace('    comp(C(14), C(16), rows[1], "C5 1µF")',
              '    comp(C(14), C(16), rows[1], "C5 1µF")\n    s.text(755, 250, "+", size=13, fill=INK, weight="700")\n    s.text(695, 250, "−", size=13, fill=INK, weight="700")')
s = s.replace('    comp(C(16), C(18), rows[2], "C8 1nF")',
              '    comp(C(16), C(18), rows[2], "C8 1nF")\n    s.text(835, 285, "+", size=13, fill=INK, weight="700")\n    s.text(775, 285, "−", size=13, fill=INK, weight="700")')
s = s.replace('    vcomp(C(3), ysp, B - 42, "C6 100nF", "right")',
              '    vcomp(C(3), ysp, B - 42, "C6 100nF", "right")\n    s.text(193, 455, "+", size=13, fill=INK, weight="700")\n    s.text(193, 487, "−", size=13, fill=INK, weight="700")')

p.write_text(s, encoding="utf-8")
print("bench_a_svg 已加极性标注")
