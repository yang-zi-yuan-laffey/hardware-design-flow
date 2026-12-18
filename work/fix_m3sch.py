import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM3_schematic_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('''    for x, num, nm in ((160, "8", "VCC"), (245, "4", "RESET")):
        s.text(x, by0 - 8, num, size=12, weight="700")
        s.text(x, by0 + 20, nm, size=10, fill=GRAY)''',
'''    for x, num, nm in ((160, "8", "VCC"), (245, "4", "RESET")):
        s.text(x + 10, by0 - 8, num, size=12, weight="700", anchor="start")
        s.text(x, by0 + 20, nm, size=10, fill=GRAY)''')
s = s.replace('''    for x, num, nm in ((160, "1", "GND"), (245, "5", "CV")):
        s.text(x, by1 + 16, num, size=12, weight="700")
        s.text(x, by1 - 26, nm, size=10, fill=GRAY)''',
'''    for x, num, nm in ((160, "1", "GND"), (245, "5", "CV")):
        s.text(x + 10, by1 + 16, num, size=12, weight="700", anchor="start")
        s.text(x, by1 - 10, nm, size=10, fill=GRAY)''')
s = s.replace('''    for y, num, nm in ((230, "7", "DISCH"), (310, "2", "TRIG"), (380, "6", "THRES")):
        s.text(bx0 - 8, y + 5, num, size=12, weight="700", anchor="end")
        s.text(bx0 + 8, y + 4, nm, size=10, fill=GRAY, anchor="start")''',
'''    for y, num, nm in ((230, "7", "DISCH"), (310, "2", "TRIG"), (380, "6", "THRES")):
        s.text(bx0 - 8, y - 3, num, size=12, weight="700", anchor="end")
        s.text(bx0 + 8, y + 4, nm, size=10, fill=GRAY, anchor="start")''')
s = s.replace('    s.text(bx1 + 8, 315, "3", size=12, weight="700", anchor="start")',
              '    s.text(bx1 + 8, 300, "3", size=12, weight="700", anchor="start")')
s = s.replace('    resistor_v(s, 520, 310, 400, "R9", "10kΩ", side="right")',
              '    resistor_v(s, 520, 310, 400, "R9", "10kΩ", side="left")')
p.write_text(s, encoding="utf-8")
print("patched")
