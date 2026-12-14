import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\tools\bench_m1m3_svg.py")
s = p.read_text(encoding="utf-8")
start = s.index("def m3():")
end = s.index('if __name__ == "__main__":')
new = '''def m3():
    s = SVG(1100, 560)
    s.text(550, 36, "M3 · 风扇驱动（NE555 产生 20kHz 斩波）", size=23, weight="700")
    s.text(550, 60, "NE555 完整接法见计划文档引脚表；本图画功率部分", size=13, fill=GRAY)

    # 555 输出
    box(s, 60, 300, 150, 70, "NE555", "pin3 OUT", fill="#f0f7ff")
    s.line(210, 335, 250, 335)
    s.text(232, 322, "20kHz 50%", size=11, fill=GRAY)

    # R8
    resistor_h(s, 250, 330, 335, "R8 100Ω", "")
    s.line(330, 335, 460, 335)

    # Q2
    s.rect(460, 303, 90, 64, fill="#fff", stroke=INK, rx=4, width=1.8)
    s.text(505, 330, "Q2", size=14, weight="700")
    s.text(505, 350, "AO3400A", size=11, fill=GRAY)
    s.text(470, 297, "G", size=11, fill=GRAY)
    s.text(490, 290, "D", size=11, fill=GRAY)
    s.text(500, 380, "S", size=11, fill=GRAY)

    # 源极接地
    s.line(505, 367, 505, 400)
    gnd(s, 505, 400)

    # 漏极 → 风扇 −
    s.line(505, 290, 505, 250)
    s.line(505, 250, 520, 250)

    # 风扇
    s.rect(420, 150, 200, 80, fill="#eef7ee", stroke=GREEN, rx=6, width=2)
    s.text(520, 196, "风扇 5V", size=14, fill=GREEN, weight="600")
    s.text(430, 168, "+", size=14, fill=GRAY)
    s.text(430, 226, "−", size=14, fill=GRAY)

    # 风扇 + → 5V
    s.line(520, 150, 520, 110)
    s.text(520, 100, "+5V", size=13, fill=RED, weight="700")

    # D1 / C9 跨接风扇（画在风扇右侧）
    s.line(620, 160, 760, 160)
    s.line(620, 220, 760, 220)
    for x, name, sub in ((690, "D1", "1N5819"), (745, "C9", "100nF")):
        s.line(x, 160, x, 178)
        s.line(x, 202, x, 220)
        s.rect(x - 9, 178, 18, 24, fill="#fff", stroke=INK, rx=3)
        s.text(x + 14, 190, name, size=12, weight="600", anchor="start")
        s.text(x + 14, 206, sub, size=10, fill=GRAY, anchor="start")
    s.text(760, 150, "D1 阴极接 +5V", size=10, fill=GRAY, anchor="end")

    # 说明
    s.rect(60, 440, 980, 100, fill="#f3f6fb", stroke="#9db4d0", rx=8)
    for i, t in enumerate([
        "f = 1.44 / ((R1+2R2)·C) = 1.44 / (10.4k × 6.8n) ≈ 20.4kHz，占空比 ≈ 50%",
        "先看 pin3 波形（0–5V、20kHz）→ 接风扇测 50% 转速 → 栅极直接接 5V 测 100% → 对比",
        "C9 必须是 100nF；电解 10µF 会把斩波抹平（仿真报告已证）",
    ]):
        s.text(82, 466 + i * 24, t, size=12, anchor="start", fill=RED if i == 2 else INK)
    return s.save(str(FIGS / "moduleM3-fan.svg"))


'''
s = s[:start] + new + s[end:]
p.write_text(s, encoding="utf-8")
print("m3 rewritten")
