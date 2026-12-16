import pathlib

# ---- 1) svgkit：cap_h 标签上移，避免被电容极板挡住 ----
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\svgkit.py")
s = p.read_text(encoding="utf-8")
s = s.replace('        s.text(mid + 2, y - 24 if above else y + 34, label, size=15, weight="600")\n    if value:\n        s.text(mid + 2, y - 8 if above else y + 50, value, size=13, fill="#444")',
              '        s.text(mid + 2, y - 38 if above else y + 42, label, size=15, weight="600")\n    if value:\n        s.text(mid + 2, y - 20 if above else y + 58, value, size=13, fill="#444")')
p.write_text(s, encoding="utf-8")
print("svgkit cap_h 标签已上移")

# ---- 2) 电路图：BIAS 虚线标注 + 示波器探头虚线标注 ----
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\bench_a_svg.py")
s = p.read_text(encoding="utf-8")

s = s.replace('    s.text(205, y_bias - 14, "BIAS = 2.50 V", size=13, fill=RED, anchor="start", weight="600")',
'''    s.text(110, 196, "BIAS = 2.50 V", size=13, fill=RED, anchor="start", weight="600")
    s.line(212, 204, 296, 228, stroke=RED, width=1.4, dash="5,4")
    s.text(296, 222, "测试点", size=11, fill=RED, anchor="end")''')

s = s.replace('    s.text(436, y - 16, "AUD_A → CH1", size=14, fill=GREEN, anchor="start", weight="600")',
'''    s.text(436, y - 16, "AUD_A", size=14, fill=GREEN, anchor="start", weight="600")
    s.line(424, 400, 516, 415, stroke=GREEN, width=1.4, dash="5,4")
    s.text(520, 414, "示波器 CH1", size=12, fill=GREEN, anchor="start")''')

s = s.replace('    s.text(792, y - 16, "AUD_B → CH2", size=14, fill=GREEN, anchor="start", weight="600")',
'''    s.text(792, y - 16, "AUD_B", size=14, fill=GREEN, anchor="start", weight="600")
    s.line(764, 400, 856, 415, stroke=GREEN, width=1.4, dash="5,4")
    s.text(860, 414, "示波器 CH2", size=12, fill=GREEN, anchor="start")''')

# ---- 3) 面包板：R7/C6 分支 + BIAS 测试线 + 标注连到孔位 ----
old = s[s.index("    # R6：顶轨 → 第 5 列"):s.index("    # 底部说明")]
new = '''    # R6：顶轨 → 第 5 列（标签放左边，避开 R4 的标签）
    vcomp(C(5), T + 42, rows[0], "R6 10k", "left")

    # BIAS 节点（第 5 列）：引一根线 → 分两路给 R7 / C6，再各自到 GND
    ysp = 380
    s.line(C(5), rows[4], C(5), ysp, stroke="#e67e22", width=2.0)
    s.line(C(2), ysp, C(5), ysp, stroke="#e67e22", width=2.0)
    vcomp(C(2), ysp, B - 42, "R7 10k", "left")
    vcomp(C(3), ysp, B - 42, "C6 100nF", "right")
    # BIAS 测试点：从节点再引一根线，末端标注 BIAS
    s.line(C(5), ysp, C(5), 468, stroke="#e67e22", width=2.0)
    s.circle(C(5), 468, 5, fill="#fff", stroke="#e67e22", width=1.8)
    s.text(C(5), 494, "BIAS", size=13, fill=RED, weight="700")

    # A / B 路元件
    comp(C(5), C(9), rows[0], "R4 10k")
    comp(C(7), C(9), rows[1], "C4 1µF")
    comp(C(9), C(11), rows[2], "C7 1nF")
    comp(C(12), C(16), rows[0], "R5 10k")
    comp(C(14), C(16), rows[1], "C5 1µF")
    comp(C(16), C(18), rows[2], "C8 1nF")

    # BIAS 跳线：5 → 12（走 D 行，避开元件）
    yj = rows[3]
    s.poly([(C(5), yj), (C(5), yj + 12), (C(12), yj + 12), (C(12), yj)],
           stroke="#e67e22", width=2.0)
    s.text((C(5) + C(12)) / 2, yj + 30, "BIAS 跳线 5→12", size=11, fill="#e67e22")

    # C7 / C8 的 GND 侧 → 底轨
    for col in (11, 18):
        s.poly([(C(col), rows[2] + 9), (C(col), 400), (C(col), B - 42)],
               stroke="#1a1a1a", width=1.8)
    s.text(C(11) + 6, 415, "→ GND", size=11, fill="#1a1a1a", anchor="start")
    s.text(C(18) + 6, 415, "→ GND", size=11, fill="#1a1a1a", anchor="start")

    # 听筒触点 / 示波器探头：从 E 行孔位引线到板上
    for col, text, color in ((7, "听筒触点 A", "#8e44ad"), (9, "CH1\\nAUD_A", GREEN),
                             (14, "听筒触点 B", "#8e44ad"), (16, "CH2\\nAUD_B", GREEN)):
        s.line(C(col), rows[4], C(col), 468, stroke=color, width=1.6)
        s.arrow(C(col), 468, C(col), 482, stroke=color, width=1.6)
        s.text(C(col), 505, text, size=12, fill=color)

'''
s = s.replace(old, new)
p.write_text(s, encoding="utf-8")
print("benchA 图已改")
