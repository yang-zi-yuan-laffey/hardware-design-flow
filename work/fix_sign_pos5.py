import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM1_breadboard_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('    s.text(320, 301, "+", size=13, fill=INK, weight="700")\n    s.text(250, 301, "−", size=13, fill=INK, weight="700")',
              '    s.text(321, 309, "+", size=13, fill=INK, weight="700")\n    s.text(249, 309, "−", size=13, fill=INK, weight="700")')
s = s.replace('''    for yy in (210, 245, 280):
        s.text(855, yy - 24, "+", size=13, fill=INK, weight="700")
        s.text(915, yy - 24, "−", size=13, fill=INK, weight="700")''',
'''    for yy in (210, 245, 280):
        s.text(845, yy - 6, "+", size=13, fill=INK, weight="700")
        s.text(925, yy - 6, "−", size=13, fill=INK, weight="700")''')
p.write_text(s, encoding="utf-8")
print("ok")
