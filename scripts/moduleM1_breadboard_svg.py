"""M1 电源模块 · 面包板接线图（与 M2 的 benchA-breadboard 同风格）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svgkit import SVG, INK, WIRE, RED, GREEN, GRAY

FIGS = Path(__file__).resolve().parents[1] / "fan-board/work/figs"


def m1_breadboard():
    s = SVG(1160, 720)

    s.text(580, 38, "M1 · 电源模块 面包板接线图", size=24, weight="700")
    s.text(580, 62, "顶轨 = VBAT（3.7V），底轨 = GND；一列 = 一个节点；只用 A–E 组",
           size=13, fill=GRAY)

    L, R, T, B = 70, 1090, 100, 600
    s.rect(L, T, R - L, B - T, fill="#f8f7f1", stroke="#bdb8a8", rx=10, width=2)

    # 电源轨
    s.rect(L + 20, T + 12, R - L - 40, 30, fill="#fdecea", stroke="#e6b0aa", rx=4)
    s.text(L + 30, T + 31, "VBAT 轨 ＝ 可调电源 3.7V（+ 接顶轨，− 接底轨），限流 100mA",
           size=12, fill=RED, anchor="start", weight="700")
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

    # ---- Q1 转接板：3 个引脚占第 5/6/7 列（G-S-D）----
    s.rect(C(5) - 22, 195, (C(7) - C(5)) + 44, 75,
           fill="#fff", stroke=INK, rx=6, width=2)
    s.text((C(5) + C(7)) / 2, 228, "Q1", size=15, weight="700")
    s.text((C(5) + C(7)) / 2, 250, "AO3401A", size=11, fill=GRAY)
    s.text((C(5) + C(7)) / 2, 270, "转接板", size=11, fill=GRAY)
    for col, nm in ((5, "G"), (6, "S"), (7, "D")):
        s.text(C(col), 282, nm, size=11, fill=GRAY)

    # F1：顶轨 → 第 7 列（D）
    s.poly([(C(7), T + 42), (C(7), 195)], stroke="#c0392b", width=2.0)
    s.text(C(7) + 8, 175, "F1 PTC / 没有→跳线短接", size=11, fill="#c0392b", anchor="start")

    # R1：第 5 列 → 底轨
    vcomp(C(5), rows[4], B - 42, "R1 100k", "left")

    # ---- VIN（第 6 列）→ 模块 IN+ ----
    s.poly([(C(6), 350), (C(10), 350), (C(10), 322)],
           stroke="#2f6fbf", width=1.8)
    s.text((C(6) + C(10)) / 2, 338, "VIN → IN+", size=11, fill=WIRE)

    # ---- 升压模块（横跨 10–17 列）----
    s.rect(C(10) - 22, 195, (C(17) - C(10)) + 44, 105,
           fill="#fffbe6", stroke="#c9a227", rx=6, width=2)
    s.text((C(10) + C(17)) / 2, 232, "升压模块", size=15, weight="700")
    s.text((C(10) + C(17)) / 2, 256, "3.7V → 5V", size=12, fill=GRAY)
    s.text((C(10) + C(17)) / 2, 280, "短接 A-B 选 5V", size=12, fill=RED, weight="600")
    for col, nm in ((10, "IN+"), (11, "IN−"), (16, "OUT+"), (17, "OUT−")):
        s.text(C(col), 314, nm, size=11, fill=GRAY)

    # IN− / OUT− → 底轨
    for col in (11, 17):
        s.poly([(C(col), 322), (C(col), B - 42)], stroke="#1a1a1a", width=1.8)

    # OUT+ → V5（第 19 列）
    s.poly([(C(16), 322), (C(16), 360), (C(19), 360), (C(19), 322)],
           stroke="#1e8449", width=1.8)

    # ---- C1：第 4 列（GND）↔ 第 6 列（VIN），放 D 行避开 R1 ----
    comp(C(4), C(6), 315, "C1 10µF")
    # C1 10µF 极性：+ 接 VIN（第6列），− 接 GND（第4列）
    s.text(295, 320, "+", size=11, fill=INK, weight="700")
    s.text(275, 320, "−", size=11, fill=INK, weight="700")
    s.poly([(C(4), 317), (C(4), B - 42)], stroke="#1a1a1a", width=1.8)

    # ---- V5 输出电容：第 19 列 ↔ 第 21 列（第 21 列→GND）----
    comp(C(19), C(21), 210, "C2 10µF")
    comp(C(19), C(21), 245, "C3 1µF")
    comp(C(19), C(21), 280, "C10 100nF")
    # 输出电容极性：+ 接 V5（第19列），− 接 GND（第21列）
    for yy in (210, 245, 280):
        s.text(875, yy + 5, "+", size=11, fill=INK, weight="700")
        s.text(895, yy + 5, "−", size=11, fill=INK, weight="700")
    s.poly([(C(21), 318), (C(21), B - 42)], stroke="#1a1a1a", width=1.8)

    # ---- 节点名 ----
    s.text(C(1), 394, "VBAT（顶轨）", size=12, fill=RED, weight="700", anchor="start")
    for col, name, color in ((6, "VIN", WIRE), (19, "V5 5.0V", RED)):
        s.rect(C(col) - 36, 380, 72, 20, fill="#f8f7f1", stroke="none")
        s.text(C(col), 394, name, size=13, fill=color, weight="700")

    # ---- 底部说明 ----
    s.rect(L, 600, R - L, 60, fill="#fff8e1", stroke="#e0c97f", rx=5)
    s.text((L + R) / 2, 624,
           "顺序：① 模块单独上电（3.7V → 短接 A-B → OUT+=5.0V）→ ② 接 Q1/F1 → ③ 反接 → ④ 带载 → ⑤ 纹波",
           size=13, anchor="middle")
    s.text((L + R) / 2, 646,
           "颜色：红=VBAT，黑=GND，蓝=VIN，绿=V5 ｜ Q1 脚序以丝印为准；F1 没有则跳线短接",
           size=11, fill=GRAY, anchor="middle")

    out = s.save(str(FIGS / "moduleM1-breadboard.svg"))
    from pin_dots import add_pin_dots
    add_pin_dots(out)
    return out


if __name__ == "__main__":
    print(m1_breadboard())
