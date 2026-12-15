import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\bench_m1m3_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('    s.text(60, y - 30, "3.7V 输入", size=13, weight="600", anchor="start")',
              '    s.text(60, y - 48, "3.7V 输入", size=13, weight="600", anchor="start")')
s = s.replace('    s.text(60, y - 10, "可调电源 限流100mA", size=11, fill=GRAY, anchor="start")',
              '    s.text(60, y - 28, "可调电源 限流100mA", size=11, fill=GRAY, anchor="start")')
p.write_text(s, encoding="utf-8")
print("输入标注上移")
