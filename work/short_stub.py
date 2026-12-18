import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM3_breadboard_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace("s.poly([(C(col), rows[4]), (C(col), 300)], stroke=RED, width=2.0)",
              "s.poly([(C(col), rows[4]), (C(col), 330)], stroke=RED, width=2.0)")
p.write_text(s, encoding="utf-8")
