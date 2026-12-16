import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\bench_a_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('    s.text(296, 222, "测试点", size=11, fill=RED, anchor="end")\n', '')
p.write_text(s, encoding="utf-8")
print("removed 测试点 text")
