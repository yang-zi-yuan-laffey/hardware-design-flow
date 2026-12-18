import pathlib
# 1) M2: C5 / C8 signs inside their boxes
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\bench_a_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('s.text(735, 250, "+", size=11', 's.text(695, 250, "+", size=11')
s = s.replace('s.text(715, 250, "−", size=11', 's.text(675, 250, "−", size=11')
s = s.replace('s.text(815, 285, "−", size=11', 's.text(775, 285, "−", size=11')
s = s.replace('s.text(795, 285, "+", size=11', 's.text(755, 285, "+", size=11')
p.write_text(s, encoding="utf-8")

# 2) M3 schematic: D / S labels off the wires
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM3_schematic_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('s.text(585, 268, "D", size=11, fill=GRAY)', 's.text(596, 272, "D", size=11, fill=GRAY, anchor="start")')
s = s.replace('s.text(585, 356, "S", size=11, fill=GRAY)', 's.text(596, 358, "S", size=11, fill=GRAY, anchor="start")')
p.write_text(s, encoding="utf-8")

# 3) M3 breadboard: pin numbers / labels / fan box
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM3_breadboard_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('s.text(C(i), by0 - 8, str(k + 1), size=12, weight="700")',
              's.text(C(i) + 8, by0 - 10, str(k + 1), size=12, weight="700", anchor="start")')
old = '''    s.poly([(C(8), rows[4]), (C(8), T + 42)], stroke=RED, width=2.0)
    s.poly([(C(12), rows[4]), (C(12), T + 42)], stroke=RED, width=2.0)'''
new = '''    for col in (8, 12):
        s.poly([(C(col), rows[4]), (C(col), 300)], stroke=RED, width=2.0)
        s.text(C(col) + 8, 345, "→+5V", size=10, fill=RED, anchor="start", weight="700")'''
assert old in s
s = s.replace(old, new)
s = s.replace('vcomp(C(16), rows[3], 430, "R9 10k", "right")', 'vcomp(C(16), rows[3], 430, "R9 10k", "left")')
s = s.replace('        s.text(C(col), 284, nm, size=11, fill=GRAY)',
              '        s.text(C(col) + 8, 282, nm, size=11, fill=GRAY, anchor="start")')
s = s.replace('s.rect(C(19), 190, C(22) - C(19), 80, fill="#eef7ee", stroke=GREEN, rx=6, width=2)',
              's.rect(C(19), 180, C(22) - C(19), 70, fill="#eef7ee", stroke=GREEN, rx=6, width=2)')
s = s.replace('s.text((C(19) + C(22)) / 2, 236, "风扇 5V"', 's.text((C(19) + C(22)) / 2, 226, "风扇 5V"')
s = s.replace('s.text(C(19) + 12, 212, "+", size=14', 's.text(C(19) + 12, 202, "+", size=14')
s = s.replace('s.text(C(19) + 12, 258, "−", size=14', 's.text(C(19) + 12, 244, "−", size=14')
s = s.replace('s.poly([(C(20), 190), (C(20), T + 42)]', 's.poly([(C(20), 180), (C(20), T + 42)]')
s = s.replace('(C(21), 270)]', '(C(21), 250)]')
p.write_text(s, encoding="utf-8")
print("patched all")
