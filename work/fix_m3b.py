import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\tools\bench_m1m3_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('    s.line(505, 290, 505, 250)\n    s.line(505, 250, 520, 250)',
              '    s.line(505, 290, 505, 230)\n    s.line(505, 230, 520, 230)')
s = s.replace('    s.text(232, 322, "20kHz 50%", size=11, fill=GRAY)',
              '    s.text(232, 352, "20kHz 50%", size=11, fill=GRAY)')
s = s.replace('for x, name, sub in ((690, "D1", "1N5819"), (745, "C9", "100nF")):',
              'for x, name, sub in ((680, "D1", "1N5819"), (770, "C9", "100nF")):')
p.write_text(s, encoding="utf-8")
print("ok")
