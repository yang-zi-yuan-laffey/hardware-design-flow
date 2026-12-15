import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM1_breadboard_svg.py")
s = p.read_text(encoding="utf-8")

# 1) F1：红色实线
s = s.replace('''    s.poly([(C(7), T + 42), (C(7), 195)], stroke="#e67e22", width=1.8, dash="6,4")
    s.text(C(7) + 8, 175, "F1 PTC / 没有→跳线短接", size=11, fill="#e67e22", anchor="start")''',
'''    s.poly([(C(7), T + 42), (C(7), 195)], stroke="#c0392b", width=2.0)
    s.text(C(7) + 8, 175, "F1 PTC / 没有→跳线短接", size=11, fill="#c0392b", anchor="start")''')

# 2) VIN → IN+：蓝色实线
s = s.replace('''    s.poly([(C(6), 360), (C(10), 360), (C(10), 322)],
           stroke="#2f6fbf", width=1.8, dash="5,4")
    s.text((C(6) + C(10)) / 2, 350, "VIN → IN+", size=11, fill=WIRE)''',
'''    s.poly([(C(6), 360), (C(10), 360), (C(10), 322)],
           stroke="#2f6fbf", width=1.8)
    s.text((C(6) + C(10)) / 2, 350, "VIN → IN+", size=11, fill=WIRE)''')

# 3) IN− / OUT− → 底轨：黑色实线
s = s.replace('''    for col in (11, 17):
        s.poly([(C(col), 322), (C(col), B - 42)], stroke="#2f6fbf", width=1.8, dash="5,4")''',
'''    for col in (11, 17):
        s.poly([(C(col), 322), (C(col), B - 42)], stroke="#1a1a1a", width=1.8)''')

# 4) OUT+ → V5：绿色实线
s = s.replace('''    s.poly([(C(16), 322), (C(16), 360), (C(19), 360), (C(19), 322)],
           stroke="#2f6fbf", width=1.8, dash="5,4")''',
'''    s.poly([(C(16), 322), (C(16), 360), (C(19), 360), (C(19), 322)],
           stroke="#1e8449", width=1.8)''')

# 5) C1 左右对调：GND 在左（第 4 列），VIN 在右（第 6 列）
s = s.replace('''    # ---- C1：VIN（第 6 列）↔ 第 8 列 ----
    comp(C(6), C(8), 350, "C1 10µF")
    s.poly([(C(8), 352), (C(8), B - 42)], stroke="#2f6fbf", width=1.8, dash="5,4")''',
'''    # ---- C1：第 4 列（GND）↔ 第 6 列（VIN）----
    comp(C(4), C(6), 350, "C1 10µF")
    s.poly([(C(4), 352), (C(4), B - 42)], stroke="#1a1a1a", width=1.8)''')

# 6) C2/C3/C10 的 GND：黑色实线
s = s.replace('''    s.poly([(C(21), 318), (C(21), B - 42)], stroke="#2f6fbf", width=1.8, dash="5,4")''',
'''    s.poly([(C(21), 318), (C(21), B - 42)], stroke="#1a1a1a", width=1.8)''')

# 7) 底部说明加颜色图例
s = s.replace('''    s.text((L + R) / 2, 646,
           "Q1 转接板脚序以实物丝印为准；F1 没有时用跳线短接；模块引脚以丝印为准",
           size=11, fill=GRAY, anchor="middle")''',
'''    s.text((L + R) / 2, 646,
           "颜色：红=VBAT，黑=GND，蓝=VIN，绿=V5 ｜ Q1 脚序以丝印为准；F1 没有则跳线短接",
           size=11, fill=GRAY, anchor="middle")''')

p.write_text(s, encoding="utf-8")
print("M1 接线图已改")

# SKILL：加配色规则，并去掉“虚线”的坏习惯提示
for pth in [r"D:\大肥鱼工作区\circuit\SKILL.md",
            r"C:\Users\28065\.dsh\skills\hardware-design-flow\SKILL.md"]:
    p = pathlib.Path(pth); s = p.read_text(encoding="utf-8")
    anchor = "- 用户没有的元件，**清单里要写明替代做法**（如 PTC → 跳线短接），并在图上对应位置标注"
    add = ("\n- **接线图配色**：电源轨引出线用红（正极）/ 黑（GND）；元件之间的连线用其他颜色（如 VIN 蓝、V5 绿）；"
           "**不用虚线**（没有语义）；线尽量横平竖直，避免交叉")
    if "接线图配色" not in s:
        s = s.replace(anchor, anchor + add)
        p.write_text(s, encoding="utf-8")
        print("SKILL 配色规则已加")
