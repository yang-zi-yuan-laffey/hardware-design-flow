import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM3_breadboard_svg.py")
s = p.read_text(encoding="utf-8")

start = s.index("    # S（第17列）→ GND")
end = s.index("    # 底部说明")
new = '''    # G/S/D 引脚桩：从转接板底部（265）到 D 行（315）
    for col in (16, 17, 18):
        s.line(C(col), 265, C(col), rows[3], stroke=INK, width=1.6)

    # S（第17列）→ GND
    s.poly([(C(17), rows[3]), (C(17), B - 42)], stroke=INK, width=1.8)

    # D（第18列）→ 风扇 −
    s.poly([(C(18), rows[3]), (C(21), rows[3]), (C(21), 270)], stroke="#1e5fa8", width=1.8)

    # ---- 风扇（第 19–22 列，y 190–270）----
    s.rect(C(19), 190, C(22) - C(19), 80, fill="#eef7ee", stroke=GREEN, rx=6, width=2)
    s.text((C(19) + C(22)) / 2, 236, "风扇 5V", size=14, fill=GREEN, weight="600")
    s.text(C(19) + 12, 212, "+", size=14, fill=GRAY)
    s.text(C(19) + 12, 258, "−", size=14, fill=GRAY)
    # 风扇 + → +5V（顶部）；风扇 − 从 (C21,270) 下行 → 上面接到 Q2 漏极
    s.poly([(C(20), 190), (C(20), T + 42)], stroke=RED, width=2.0)

    # D1 / C9 跨接风扇：左端第 21 列（风扇 −），右端第 24 列（+5V）
    s.poly([(C(24), T + 42), (C(24), 340)], stroke=RED, width=2.0)
    comp(C(21), C(24), 300, "C9 100nF")
    comp(C(21), C(24), 340, "D1 1N5819")
    s.text(C(21) - 6, 368, "D1 阴极 → 第 24 列(+5V)", size=11, fill=GRAY, anchor="start")

'''
s = s[:start] + new + s[end:]
p.write_text(s, encoding="utf-8")
print("patched")
