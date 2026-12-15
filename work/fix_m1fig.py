import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\bench_m1m3_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('    s = SVG(1100, 430)', '    s = SVG(1100, 490)')
s = s.replace('    s.rect(60, 300, 980, 104, fill="#f3f6fb", stroke="#9db4d0", rx=8)',
              '    s.rect(60, 356, 980, 104, fill="#f3f6fb", stroke="#9db4d0", rx=8)')
s = s.replace('        s.text(82, 328 + i * 22, t, size=12, anchor="start")',
              '        s.text(82, 384 + i * 22, t, size=12, anchor="start")')
p.write_text(s, encoding="utf-8")
print("m1 图框下移")
