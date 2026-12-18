import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM1_breadboard_svg.py")
s = p.read_text(encoding="utf-8")
# C1：+ 在右端（VIN），− 在左端（GND）——贴元件两端、线稍上方
s = s.replace('    s.text(320, 301, "+", size=13, fill=INK, weight="700")\n    s.text(250, 301, "−", size=13, fill=INK, weight="700")',
              '    s.text(317, 309, "+", size=14, fill=INK, weight="700")\n    s.text(253, 309, "−", size=14, fill=INK, weight="700")')
# C2/C3/C10：+ 在左端（V5 第19列），− 在右端（GND 第21列）
s = s.replace('''    for yy in (210, 245, 280):
        s.text(855, yy - 24, "+", size=13, fill=INK, weight="700")
        s.text(915, yy - 24, "−", size=13, fill=INK, weight="700")''',
'''    for yy in (210, 245, 280):
        s.text(853, yy - 8, "+", size=14, fill=INK, weight="700")
        s.text(917, yy - 8, "−", size=14, fill=INK, weight="700")''')
p.write_text(s, encoding="utf-8")
print("M1 breadboard signs repositioned")
