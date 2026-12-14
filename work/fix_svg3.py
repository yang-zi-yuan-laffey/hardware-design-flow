import pathlib, re
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\tools\bench_a_svg.py")
s = p.read_text(encoding="utf-8")
start = s.index("def breadboard():")
end = s.index('if __name__ == "__main__":')
new_fn = '''def breadboard():
    s = SVG(1160, 720)

    s.text(580, 38, "测试台 A · 面包板接线图", size=24, weight="700")
    s.text(580, 62, "顶轨 = +5V，底轨 = GND；一列 = 一个节点（同列 5 个孔连通）；只用 A–E 组",
           size=13, fill=GRAY)

    L, R, T, B = 70, 1090, 100, 600
    s.rect(L, T, R - L, B - T, fill="#f8f7f1", stroke="#bdb8a8", rx=10, width=2)

    # 电源轨
    s.rect(L + 20, T + 12, R - L - 40, 30, fill="#fdecea", stroke="#e6b0aa", rx=4)
    s.text(L + 30, T + 31, "+5V 轨", size=12, fill=RED, anchor="start", weight="700")
    s.rect(L + 20, B - 42, R - L - 40, 30, fill="#eaf1fb", stroke="#a9c2e0", rx=4)
    s.text(L + 30, B - 22, "GND 轨", size=12, fill=WIRE, anchor="start", weight="700")

    ncol = 24
    c0, dx = 125, 40
    colx = [c0 + i * dx for i in range(ncol)]

    rows = [210, 245, 280, 315, 350]
    for i, x in enumerate(colx):
        s.rect(x - 5, rows[0] - 14, 10, rows[-1] - rows[0] + 28, fill="#fff", stroke="#eceadf", rx=5, width=1)
        for y in rows:
            s.circle(x, y, 3.4, fill="#e9e6db", stroke="#cfcabb", width=1)
        s.text(x, 188, str(i + 1), size=11, fill="#999")

    for r, y in zip("ABCDE", rows):
        s.text(L + 34, y + 4, r, size=11, fill="#999", anchor="start")

    def C(n):
        return colx[n - 1]

    # 横放元件：标签在元件上方
    def comp(x1, x2, y, label, color=INK, lab_dy=-16):
        mid = (x1 + x2) / 2
        s.line(x1, y, mid - 18, y, stroke=color)
        s.line(mid + 18, y, x2, y, stroke=color)
        s.rect(mid - 18, y - 9, 36, 18, fill="#fff", stroke=color, rx=3, width=1.6)
        s.text(mid, y + lab_dy, label, size=13, weight="600")

    # 竖放元件：标签在一侧
    def vcomp(x, y1, y2, label, side="right", color=INK):
        mid = (y1 + y2) / 2
        s.line(x, y1, x, mid - 15, stroke=color)
        s.line(x, mid + 15, x, y2, stroke=color)
        s.rect(x - 9, mid - 15, 18, 30, fill="#fff", stroke=color, rx=3, width=1.6)
        if side == "right":
            s.text(x + 14, mid + 4, label, size=13, weight="600", anchor="start")
        else:
            s.text(x - 14, mid + 4, label, size=13, weight="600", anchor="end")

    # R6：顶轨 → 第 5 列（标签放左边，避开 R4 的标签）
    vcomp(C(5), T + 42, rows[0], "R6 10k", "left")
    # R7 / C6：第 5 列 → 底轨
    vcomp(C(5) - 10, rows[4], B - 42, "R7 10k", "left")
    vcomp(C(5) + 10, rows[4], B - 42, "C6 100nF", "right")

    # A 路
    comp(C(5), C(9), rows[0], "R4 10k")
    comp(C(7), C(9), rows[1], "C4 1µF")
    comp(C(9), C(11), rows[2], "C7 1nF")
    # B 路
    comp(C(12), C(16), rows[0], "R5 10k")
    comp(C(14), C(16), rows[1], "C5 1µF")
    comp(C(16), C(18), rows[2], "C8 1nF")

    # BIAS 跳线：5 → 12（走 D 行，避开元件）
    yj = rows[3]
    s.poly([(C(5), yj), (C(5), yj + 12), (C(12), yj + 12), (C(12), yj)],
           stroke="#e67e22", width=1.8, dash="6,4")
    s.text((C(5) + C(12)) / 2, yj + 30, "BIAS 跳线 5→12", size=11, fill="#e67e22")

    # C7 / C8 的 GND 侧 → 底轨
    for col in (11, 18):
        s.poly([(C(col), rows[2] + 9), (C(col), 400), (C(col), B - 42)],
               stroke="#2f6fbf", width=1.8, dash="5,4")
    s.text(C(11) + 6, 415, "→ GND", size=11, fill=WIRE, anchor="start")
    s.text(C(18) + 6, 415, "→ GND", size=11, fill=WIRE, anchor="start")

    # 节点名（元件下方）
    for col, name, color in ((5, "BIAS", RED), (9, "AUD_A", GREEN), (16, "AUD_B", GREEN)):
        s.text(C(col), 392, name, size=13, fill=color, weight="700")

    # 触点 / 探头标注
    for col, text, color in ((7, "听筒触点 A", "#8e44ad"), (9, "CH1", GREEN),
                             (14, "听筒触点 B", "#8e44ad"), (16, "CH2", GREEN)):
        s.line(C(col), 420, C(col), 455, stroke=color, width=1.4, dash="3,3")
        s.arrow(C(col), 455, C(col), 470, stroke=color, width=1.4)
        s.text(C(col), 488, text, size=12, fill=color)

    # 底部说明
    s.rect(L, 624, R - L, 34, fill="#fff8e1", stroke="#e0c97f", rx=5)
    s.text((L + R) / 2, 646,
           "顺序：① 只接 R6/R7/C6，测 BIAS=2.50V → ② 接 A 路 → ③ 接 B 路 → ④ 接手机/探头",
           size=13, anchor="middle")

    return s.save(str(FIGS / "benchA-breadboard.svg"))


'''
s = s[:start] + new_fn + s[end:]
p.write_text(s, encoding="utf-8")
print("breadboard rewritten")
