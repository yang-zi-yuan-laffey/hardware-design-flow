import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM1_breadboard_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('    s.text(317, 309, "+", size=14, fill=INK, weight="700")\n    s.text(253, 309, "−", size=14, fill=INK, weight="700")',
              '    s.text(320, 301, "+", size=13, fill=INK, weight="700")\n    s.text(250, 301, "−", size=13, fill=INK, weight="700")')
s = s.replace('''    for yy in (210, 245, 280):
        s.text(853, yy - 8, "+", size=14, fill=INK, weight="700")
        s.text(917, yy - 8, "−", size=14, fill=INK, weight="700")''',
'''    for yy in (210, 245, 280):
        s.text(855, yy - 24, "+", size=13, fill=INK, weight="700")
        s.text(915, yy - 24, "−", size=13, fill=INK, weight="700")''')
p.write_text(s, encoding="utf-8")
print("M1 breadboard signs restored to label-flank positions")
