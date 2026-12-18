"""M3 · 风扇驱动 面包板接线图（NE555 引脚 1–8 + 555 定时 + 功率级）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svgkit import SVG, INK, WIRE, RED, GREEN, GRAY

FIGS = Path(__file__).resolve().parents[1] / "fan-board/work/figs"


def m3_breadboard():
    s = SVG(1160, 800)

    s.text(580, 38, "M3 · 风扇驱动 面包板接线图", size=24, weight="700")
    s.text(580, 62, "顶轨 = +5V，底轨 = GND；一列 = 一个节点；NE555 引脚 1–8 依次插第 5–12 列",
           size=13, fill=GRAY)

    L, R, T, B = 70, 1090, 100, 620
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
        s.rect(x - 5, rows[0] - 14, 10, rows[-1] - rows[0] + 28,
               fill="#fff", stroke="#eceadf", rx=5, width=1)
        for y in rows:
            s.circle(x, y, 3.4, fill="#e9e6db", stroke="#cfcabb", width=1)
        s.text(x, 160, str(i + 1), size=11, fill="#999")

    for r, y in zip("ABCDE", rows):
        s.text(L + 34, y + 4, r, size=11, fill="#999", anchor="start")

    def C(n):
        return colx[n - 1]

    def comp(x1, x2, y, label, color=INK):
        mid = (x1 + x2) / 2
        s.line(x1, y, mid - 18, y, stroke=color)
        s.line(mid + 18, y, x2, y, stroke=color)
        s.rect(mid - 18, y - 9, 36, 18, fill="#fff", stroke=color, rx=3, width=1.6)
        s.text(mid, y - 14, label, size=13, weight="600")

    def vcomp(x, y1, y2, label, side="right", color=INK):
        mid = (y1 + y2) / 2
        s.line(x, y1, x, mid - 15, stroke=color)
        s.line(x, mid + 15, x, y2, stroke=color)
        s.rect(x - 9, mid - 15, 18, 30, fill="#fff", stroke=color, rx=3, width=1.6)
        if side == "right":
            s.text(x + 14, mid + 4, label, size=13, weight="600", anchor="start")
        else:
            s.text(x - 14, mid + 4, label, size=13, weight="600", anchor="end")

    # ---- NE555（引脚 1–8 在第 5–12 列）----
    bx0, bx1, by0, by1 = C(5) - 25, C(12) + 25, 390, 530
    for i in range(5, 13):
        s.line(C(i), rows[4], C(i), by0, stroke=INK, width=1.6)
    s.rect(bx0, by0, bx1 - bx0, by1 - by0, fill="#fff", stroke=INK, rx=6, width=2)
    s.text((bx0 + bx1) / 2, 465, "NE555 (DIP-8)", size=15, weight="700")
    names = ["GND", "TRIG", "OUT", "RESET", "CV", "THRES", "DISCH", "VCC"]
    for k, i in enumerate(range(5, 13)):
        s.text(C(i) + 8, by0 - 10, str(k + 1), size=12, weight="700", anchor="start")
        s.text(C(i), by0 + 18, names[k], size=9, fill=GRAY)

    # ---- 定时网络 ----
    # +5V：pin4（第8列）、pin8（第12列）
    for col in (8, 12):
        s.poly([(C(col), rows[4]), (C(col), 330)], stroke=RED, width=2.0)
        s.text(C(col) + 8, 345, "→+5V", size=10, fill=RED, anchor="start", weight="700")

    # GND：pin1（第5列）→ 第2列 → 底轨
    s.poly([(C(5), rows[3]), (C(2), rows[3]), (C(2), B - 42)], stroke=INK, width=1.8)

    # C2 10nF：pin5（第9列）→ 第13列 → GND
    comp(C(9), C(13), rows[1], "C2 10nF")
    s.poly([(C(13), rows[1] + 2), (C(13), B - 42)], stroke=INK, width=1.8)

    # pin2（第6列）与 pin6（第10列）相连
    s.poly([(C(6), rows[2]), (C(10), rows[2])], stroke="#1e8449", width=1.8)

    # C1 6.8nF：第6列 → 第1列 → GND
    comp(C(1), C(6), rows[1], "C1 6.8nF")
    s.poly([(C(1), rows[1] + 2), (C(1), B - 42)], stroke=INK, width=1.8)

    # R2 4.7k：第6列 ↔ 第11列（第 210 行）
    comp(C(6), C(11), rows[0], "R2 4.7k")

    # R1 1k：+5V → 第11列（pin7）
    vcomp(C(11), T + 42, rows[0], "R1 1k", "right")

    # R8 100Ω：pin3（第7列）→ 第16列（Q2 栅极）
    comp(C(7), C(16), rows[3], "R8 100Ω")

    # R9 10k：第16列 → GND
    vcomp(C(16), rows[3], 430, "R9 10k", "left")
    s.poly([(C(16), 430), (C(16), B - 42)], stroke=INK, width=1.8)

    # ---- Q2 转接板（第 16–18 列，G-S-D）----
    s.rect(C(16) - 22, 190, (C(18) - C(16)) + 44, 75, fill="#fff", stroke=INK, rx=6, width=2)
    s.text((C(16) + C(18)) / 2, 222, "Q2", size=15, weight="700")
    s.text((C(16) + C(18)) / 2, 244, "AO3400A", size=11, fill=GRAY)
    s.text((C(16) + C(18)) / 2, 264, "转接板", size=11, fill=GRAY)
    for col, nm in ((16, "G"), (17, "S"), (18, "D")):
        s.text(C(col) + 8, 282, nm, size=11, fill=GRAY, anchor="start")

    # G/S/D 引脚桩：从转接板底部（265）到 D 行（315）
    for col in (16, 17, 18):
        s.line(C(col), 265, C(col), rows[3], stroke=INK, width=1.6)

    # S（第17列）→ GND
    s.poly([(C(17), rows[3]), (C(17), B - 42)], stroke=INK, width=1.8)

    # D（第18列）→ 风扇 −
    s.poly([(C(18), rows[3]), (C(21), rows[3]), (C(21), 250)], stroke="#1e5fa8", width=1.8)

    # ---- 风扇（第 19–22 列，y 190–270）----
    s.rect(C(19), 180, C(22) - C(19), 70, fill="#eef7ee", stroke=GREEN, rx=6, width=2)
    s.text((C(19) + C(22)) / 2, 226, "风扇 5V", size=14, fill=GREEN, weight="600")
    s.text(C(19) + 12, 202, "+", size=14, fill=GRAY)
    s.text(C(19) + 12, 244, "−", size=14, fill=GRAY)
    # 风扇 + → +5V（顶部）；风扇 − 从 (C21,270) 下行 → 上面接到 Q2 漏极
    s.poly([(C(20), 180), (C(20), T + 42)], stroke=RED, width=2.0)

    # D1 / C9 跨接风扇：左端第 21 列（风扇 −），右端第 24 列（+5V）
    s.poly([(C(24), T + 42), (C(24), rows[3])], stroke=RED, width=2.0)
    comp(C(21), C(24), rows[2], "C9 100nF")
    comp(C(21), C(24), rows[3], "D1 1N5819")
    s.text(C(21) - 6, 372, "D1 阴极 → 第 24 列(+5V)", size=11, fill=GRAY, anchor="start")

    # 底部说明
    s.rect(L, 630, R - L, 56, fill="#fff8e1", stroke="#e0c97f", rx=5)
    s.text((L + R) / 2, 654,
           "555 pin1=GND, pin4/8=+5V, pin5→C2 10nF→GND, pin7→R1 1k→+5V 且 →R2 4.7k→pin6, pin6 与 pin2 相连（C1 6.8nF→GND）",
           size=12, anchor="middle")
    s.text((L + R) / 2, 676,
           "pin3→R8 100Ω→Q2 栅极（R9 10k 下拉）；Q2 源极→GND，漏极→风扇−；风扇+→+5V；D1 阴极→+5V；C9 跨风扇",
           size=12, anchor="middle")

    out = s.save(str(FIGS / "moduleM3-breadboard.svg"))
    from pin_dots import add_pin_dots
    add_pin_dots(out)
    return out


if __name__ == "__main__":
    print(m3_breadboard())
