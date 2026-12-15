import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM1_breadboard_svg.py")
s = p.read_text(encoding="utf-8")
# 去掉 Q1 框上多余的三个点
s = s.replace('''    # T 型节点标记
    for col in (5, 6, 7):
        s.circle(C(col), 210, 4.5, fill="#333", stroke="#333")

''', '')
# 引脚标号上移，改走线
s = s.replace('        s.text(C(col), 316, nm, size=11, fill=GRAY)',
              '        s.text(C(col), 314, nm, size=11, fill=GRAY)')
s = s.replace('''    s.poly([(C(6), 315), (C(10), 315), (C(10), 300)],
           stroke="#2f6fbf", width=1.8, dash="5,4")
    s.text((C(6) + C(10)) / 2, 305, "VIN → IN+", size=11, fill=WIRE)''',
'''    s.poly([(C(6), 360), (C(10), 360), (C(10), 322)],
           stroke="#2f6fbf", width=1.8, dash="5,4")
    s.text((C(6) + C(10)) / 2, 350, "VIN → IN+", size=11, fill=WIRE)''')
s = s.replace('        s.poly([(C(col), 318), (C(col), B - 42)], stroke="#2f6fbf", width=1.8, dash="5,4")',
              '        s.poly([(C(col), 322), (C(col), B - 42)], stroke="#2f6fbf", width=1.8, dash="5,4")')
s = s.replace('''    s.poly([(C(16), 318), (C(16), 340), (C(19), 340), (C(19), 318)],
           stroke="#2f6fbf", width=1.8, dash="5,4")''',
'''    s.poly([(C(16), 322), (C(16), 360), (C(19), 360), (C(19), 322)],
           stroke="#2f6fbf", width=1.8, dash="5,4")''')
p.write_text(s, encoding="utf-8")
print("ok")
