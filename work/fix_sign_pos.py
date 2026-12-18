import pathlib
# --- M2 breadboard: fix C4 / C7 sign positions (should be near box ends) ---
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\bench_a_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('    s.text(395, 250, "+", size=13, fill=INK, weight="700")\n    s.text(335, 250, "−", size=13, fill=INK, weight="700")',
              '    s.text(435, 250, "+", size=13, fill=INK, weight="700")\n    s.text(375, 250, "−", size=13, fill=INK, weight="700")')
s = s.replace('    s.text(415, 285, "+", size=13, fill=INK, weight="700")\n    s.text(475, 285, "−", size=13, fill=INK, weight="700")',
              '    s.text(455, 285, "+", size=13, fill=INK, weight="700")\n    s.text(515, 285, "−", size=13, fill=INK, weight="700")')
p.write_text(s, encoding="utf-8")

# --- M1 breadboard: fix C2/C3/C10 sign positions ---
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM1_breadboard_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('''    for yy in (210, 245, 280):
        s.text(415, yy - 14, "+", size=13, fill=INK, weight="700")
        s.text(475, yy - 14, "−", size=13, fill=INK, weight="700")''',
'''    for yy in (210, 245, 280):
        s.text(855, yy - 24, "+", size=13, fill=INK, weight="700")
        s.text(915, yy - 24, "−", size=13, fill=INK, weight="700")''')
p.write_text(s, encoding="utf-8")
print("sign positions fixed")
