import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\bench_a_svg.py")
s = p.read_text(encoding="utf-8")

# 1) BIAS 跳线：虚线 → 实线
s = s.replace('''    s.poly([(C(5), yj), (C(5), yj + 12), (C(12), yj + 12), (C(12), yj)],
           stroke="#e67e22", width=1.8, dash="6,4")''',
'''    s.poly([(C(5), yj), (C(5), yj + 12), (C(12), yj + 12), (C(12), yj)],
           stroke="#e67e22", width=2.0)''')

# 2) C7 / C8 的 GND 侧：蓝色虚线 → 黑色实线
s = s.replace('''    for col in (11, 18):
        s.poly([(C(col), rows[2] + 9), (C(col), 400), (C(col), B - 42)],
               stroke="#2f6fbf", width=1.8, dash="5,4")
    s.text(C(11) + 6, 415, "→ GND", size=11, fill=WIRE, anchor="start")
    s.text(C(18) + 6, 415, "→ GND", size=11, fill=WIRE, anchor="start")''',
'''    for col in (11, 18):
        s.poly([(C(col), rows[2] + 9), (C(col), 400), (C(col), B - 42)],
               stroke="#1a1a1a", width=1.8)
    s.text(C(11) + 6, 415, "→ GND", size=11, fill="#1a1a1a", anchor="start")
    s.text(C(18) + 6, 415, "→ GND", size=11, fill="#1a1a1a", anchor="start")''')

# 3) 触点 / 探头标注：虚线 → 实线
s = s.replace('        s.line(C(col), 420, C(col), 455, stroke=color, width=1.4, dash="3,3")',
              '        s.line(C(col), 420, C(col), 455, stroke=color, width=1.4)')
p.write_text(s, encoding="utf-8")
print("benchA 接线图已改为实线配色")
