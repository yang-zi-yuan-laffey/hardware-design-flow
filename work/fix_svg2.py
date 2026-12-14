import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\tools\bench_a_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('    s.line(205, y_bias, 830, y_bias)', '    s.line(150, y_bias, 830, y_bias)')
s = s.replace('    node(s, 300, y_bias)',
              '    node(s, 300, y_bias)\n    for _x in (168, 236, 420, 760):\n        node(s, _x, y_bias)')
p.write_text(s, encoding="utf-8")
print("ok")
