import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\bench_a_svg.py")
s = p.read_text(encoding="utf-8")
# 把符号放进元件盒内：C4/C5/C7/C8 横放 → 盒内左右各一个
s = s.replace('''    s.text(433, 269, "+", size=14, fill=INK, weight="700")
    s.text(377, 269, "−", size=14, fill=INK, weight="700")''',
'''    s.text(415, 250, "+", size=11, fill=INK, weight="700")
    s.text(395, 250, "−", size=11, fill=INK, weight="700")''')
s = s.replace('''    s.text(457, 304, "+", size=14, fill=INK, weight="700")
    s.text(513, 304, "−", size=14, fill=INK, weight="700")''',
'''    s.text(495, 285, "−", size=11, fill=INK, weight="700")
    s.text(475, 285, "+", size=11, fill=INK, weight="700")''')
s = s.replace('''    s.text(753, 269, "+", size=14, fill=INK, weight="700")
    s.text(697, 269, "−", size=14, fill=INK, weight="700")''',
'''    s.text(735, 250, "+", size=11, fill=INK, weight="700")
    s.text(715, 250, "−", size=11, fill=INK, weight="700")''')
s = s.replace('''    s.text(777, 304, "+", size=14, fill=INK, weight="700")
    s.text(833, 304, "−", size=14, fill=INK, weight="700")''',
'''    s.text(815, 285, "−", size=11, fill=INK, weight="700")
    s.text(795, 285, "+", size=11, fill=INK, weight="700")''')
# C6 竖放：盒内上下
s = s.replace('''    s.text(186, 449, "+", size=14, fill=INK, weight="700")
    s.text(186, 503, "−", size=14, fill=INK, weight="700")''',
'''    s.text(205, 466, "+", size=11, fill=INK, weight="700")
    s.text(205, 481, "−", size=11, fill=INK, weight="700")''')
p.write_text(s, encoding="utf-8")

# M1 面包板同样处理
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM1_breadboard_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('''    s.text(321, 309, "+", size=13, fill=INK, weight="700")
    s.text(249, 309, "−", size=13, fill=INK, weight="700")''',
'''    s.text(295, 320, "+", size=11, fill=INK, weight="700")
    s.text(275, 320, "−", size=11, fill=INK, weight="700")''')
s = s.replace('''    for yy in (210, 245, 280):
        s.text(845, yy - 6, "+", size=13, fill=INK, weight="700")
        s.text(925, yy - 6, "−", size=13, fill=INK, weight="700")''',
'''    for yy in (210, 245, 280):
        s.text(875, yy + 5, "+", size=11, fill=INK, weight="700")
        s.text(895, yy + 5, "−", size=11, fill=INK, weight="700")''')
p.write_text(s, encoding="utf-8")
print("polarity signs moved inside component boxes")
