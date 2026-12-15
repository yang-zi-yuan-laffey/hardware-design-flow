import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM1_breadboard_svg.py")
s = p.read_text(encoding="utf-8")
# C1 移到 D 行，避开 R1（第 5 列）
s = s.replace('''    # ---- C1：第 4 列（GND）↔ 第 6 列（VIN）----
    comp(C(4), C(6), 350, "C1 10µF")
    s.poly([(C(4), 352), (C(4), B - 42)], stroke="#1a1a1a", width=1.8)''',
'''    # ---- C1：第 4 列（GND）↔ 第 6 列（VIN），放 D 行避开 R1 ----
    comp(C(4), C(6), 315, "C1 10µF")
    s.poly([(C(4), 317), (C(4), B - 42)], stroke="#1a1a1a", width=1.8)''')
# VIN→IN+ 走到 E 行，避开 C1 标签
s = s.replace('''    s.poly([(C(6), 360), (C(10), 360), (C(10), 322)],
           stroke="#2f6fbf", width=1.8)
    s.text((C(6) + C(10)) / 2, 350, "VIN → IN+", size=11, fill=WIRE)''',
'''    s.poly([(C(6), 350), (C(10), 350), (C(10), 322)],
           stroke="#2f6fbf", width=1.8)
    s.text((C(6) + C(10)) / 2, 338, "VIN → IN+", size=11, fill=WIRE)''')
# G/S/D 标注上移一点，给 C1 标签让位
s = s.replace('        s.text(C(col), 290, nm, size=11, fill=GRAY)',
              '        s.text(C(col), 282, nm, size=11, fill=GRAY)')
p.write_text(s, encoding="utf-8")
print("ok")
