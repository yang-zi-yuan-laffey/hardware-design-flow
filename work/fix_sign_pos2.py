import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\bench_a_svg.py")
s = p.read_text(encoding="utf-8")
# C4：+ 右端(第9列)，− 左端(第7列) —— 移到线下方
s = s.replace('    s.text(435, 250, "+", size=13, fill=INK, weight="700")\n    s.text(375, 250, "−", size=13, fill=INK, weight="700")',
              '    s.text(433, 269, "+", size=14, fill=INK, weight="700")\n    s.text(377, 269, "−", size=14, fill=INK, weight="700")')
# C5：+ 右端(第16列)，− 左端(第14列)
s = s.replace('    s.text(755, 250, "+", size=13, fill=INK, weight="700")\n    s.text(695, 250, "−", size=13, fill=INK, weight="700")',
              '    s.text(753, 269, "+", size=14, fill=INK, weight="700")\n    s.text(697, 269, "−", size=14, fill=INK, weight="700")')
# C7：+ 左端(第9列)，− 右端(第11列)
s = s.replace('    s.text(455, 285, "+", size=13, fill=INK, weight="700")\n    s.text(515, 285, "−", size=13, fill=INK, weight="700")',
              '    s.text(457, 304, "+", size=14, fill=INK, weight="700")\n    s.text(513, 304, "−", size=14, fill=INK, weight="700")')
# C8：+ 左端(第16列)，− 右端(第18列)
s = s.replace('    s.text(775, 285, "+", size=13, fill=INK, weight="700")\n    s.text(835, 285, "−", size=13, fill=INK, weight="700")',
              '    s.text(777, 304, "+", size=14, fill=INK, weight="700")\n    s.text(833, 304, "−", size=14, fill=INK, weight="700")')
# C6：+ 上（BIAS 侧），− 下（GND 侧）—— 放元件左侧、上下各一个，不压线
s = s.replace('    s.text(193, 455, "+", size=13, fill=INK, weight="700")\n    s.text(193, 487, "−", size=13, fill=INK, weight="700")',
              '    s.text(186, 449, "+", size=14, fill=INK, weight="700")\n    s.text(186, 503, "−", size=14, fill=INK, weight="700")')
p.write_text(s, encoding="utf-8")
print("M2 breadboard signs repositioned")
