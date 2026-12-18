import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM3_breadboard_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('    s.poly([(C(24), T + 42), (C(24), 340)], stroke=RED, width=2.0)\n    comp(C(21), C(24), 300, "C9 100nF")\n    comp(C(21), C(24), 340, "D1 1N5819")',
              '    s.poly([(C(24), T + 42), (C(24), rows[3])], stroke=RED, width=2.0)\n    comp(C(21), C(24), rows[2], "C9 100nF")\n    comp(C(21), C(24), rows[3], "D1 1N5819")')
s = s.replace('    s.text(C(21) - 6, 368, "D1 阴极 → 第 24 列(+5V)", size=11, fill=GRAY, anchor="start")',
              '    s.text(C(21) - 6, 372, "D1 阴极 → 第 24 列(+5V)", size=11, fill=GRAY, anchor="start")')
p.write_text(s, encoding="utf-8")
print("ok")
