"""测试台 A（音频前端）两张图：电路图 + 面包板接线图。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svgkit import (SVG, INK, WIRE, RED, GREEN, GRAY, resistor_v, resistor_h,
                    cap_v, cap_h, gnd, vcc, node, port)

FIGS = Path(__file__).resolve().parents[1] / "fan-board/work/figs"


def _pol(s, x, y1, y2, plus_top=True, side="right"):
    """在电容旁标 + / −（极性电容的朝向）"""
    tx = x + 20 if side == "right" else x - 20
    a, b = ("+", "−") if plus_top else ("−", "+")
    s.text(tx, (y1 + y2) / 2 - 8, a, size=13, fill=INK, weight="700")
    s.text(tx, (y1 + y2) / 2 + 14, b, size=13, fill=INK, weight="700")


# ======================================================================
# 图 1：电路图
# ======================================================================
def circuit():
    s = SVG(1120, 720)

    s.text(560, 40, "测试台 A · 音频前端（听筒信号 → ADC 输入）", size=24, weight="700")
    s.text(560, 64, "与板子原理图同一电路；面包板验证用", size=13, fill=GRAY)

    # 电源 + 偏置
    vcc(s, 300, 118, "+5V")
    s.line(300, 118, 300, 150)
    resistor_v(s, 300, 150, 212, "R6", "10kΩ", side="left")
    s.line(300, 212, 300, 232)

    y_bias = 232
    s.line(150, y_bias, 830, y_bias)
    node(s, 300, y_bias)
    for _x in (168, 236, 420, 760):
        node(s, _x, y_bias)
    s.text(110, 196, "BIAS = 2.50 V", size=13, fill=RED, anchor="start", weight="600")
    s.line(212, 204, 296, 228, stroke=RED, width=1.4, dash="5,4")

    # R7 下拉（标签放右边，避开 C6）
    resistor_v(s, 236, y_bias, 300, "R7", "10kΩ", side="right")
    gnd(s, 236, 300)

    # C6 滤波
    cap_v(s, 168, y_bias, 306, "C6", "100nF", side="left")
    _pol(s, 168, y_bias, 306, plus_top=True)
    gnd(s, 168, 306)

    # 通道 A
    y = 400
    resistor_v(s, 420, y_bias, y, "R4", "10kΩ", side="left")
    node(s, 420, y)
    cap_h(s, 300, 420, y, "C4", "1µF")
    s.text(374, 418, "+", size=13, fill=INK, weight="700")
    s.text(346, 418, "−", size=13, fill=INK, weight="700")
    port(s, 300, y, "A", side="left")
    s.text(287, y - 34, "听筒触点 A", size=12, fill=GRAY)
    cap_v(s, 420, y, 500, "C7", "1nF", side="right")
    _pol(s, 420, y, 500, plus_top=True, side="left")
    gnd(s, 420, 500)
    s.text(436, y - 16, "AUD_A", size=14, fill=GREEN, anchor="start", weight="600")
    s.line(424, 400, 516, 415, stroke=GREEN, width=1.4, dash="5,4")
    s.text(520, 414, "示波器 CH1", size=12, fill=GREEN, anchor="start")

    # 通道 B
    resistor_v(s, 760, y_bias, y, "R5", "10kΩ", side="left")
    node(s, 760, y)
    cap_h(s, 640, 760, y, "C5", "1µF")
    s.text(714, 418, "+", size=13, fill=INK, weight="700")
    s.text(686, 418, "−", size=13, fill=INK, weight="700")
    port(s, 640, y, "B", side="left")
    s.text(627, y - 34, "听筒触点 B", size=12, fill=GRAY)
    cap_v(s, 760, y, 500, "C8", "1nF", side="right")
    _pol(s, 760, y, 500, plus_top=True, side="left")
    gnd(s, 760, 500)
    s.text(792, y - 16, "AUD_B", size=14, fill=GREEN, anchor="start", weight="600")
    s.line(764, 400, 856, 415, stroke=GREEN, width=1.4, dash="5,4")
    s.text(860, 414, "示波器 CH2", size=12, fill=GREEN, anchor="start")

    # 说明框
    s.rect(60, 566, 1000, 132, fill="#f3f6fb", stroke="#9db4d0", rx=8)
    s.text(82, 596, "接法与判据", size=15, weight="700", anchor="start")
    for i, (t, c) in enumerate([
        ("① 上电 5.0 V（限流 50 mA）→ 测 BIAS = 2.50 V ± 0.05 V", INK),
        ("② 手机接听筒触点，播放正弦（1k / 3k / 6k）；示波器 AC 耦合、1× 探头", INK),
        ("③ 判据：6 kHz 差分峰峰 ≥ 120 mV；底噪 < 30 mVpp；1k 与 6k 幅度差 < 2 dB", RED),
        ("④ 手机地与面包板地必须相连（听筒信号以手机地为基准）", RED),
    ]):
        s.text(82, 622 + i * 24, t, size=13, anchor="start", fill=c)

    return s.save(str(FIGS / "benchA-schematic.svg"))


# ======================================================================
# 图 2：面包板接线图
# ======================================================================
def breadboard():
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
        s.text(x, 160, str(i + 1), size=11, fill="#999")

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

    # BIAS 节点（第 5 列）：引一根线 → 分两路给 R7 / C6，再各自到 GND
    ysp = 380
    s.line(C(5), rows[4], C(5), ysp, stroke="#e67e22", width=2.0)
    s.line(C(2), ysp, C(5), ysp, stroke="#e67e22", width=2.0)
    vcomp(C(2), ysp, B - 42, "R7 10k", "left")
    vcomp(C(3), ysp, B - 42, "C6 100nF", "right")
    s.text(205, 466, "+", size=11, fill=INK, weight="700")
    s.text(205, 481, "−", size=11, fill=INK, weight="700")
    # BIAS 测试点：从节点再引一根线，末端标注 BIAS
    s.line(C(5), ysp, C(5), 468, stroke="#e67e22", width=2.0)
    s.circle(C(5), 468, 5, fill="#fff", stroke="#e67e22", width=1.8)
    s.text(C(5), 494, "BIAS", size=13, fill=RED, weight="700")

    # A / B 路元件
    comp(C(5), C(9), rows[0], "R4 10k")
    comp(C(7), C(9), rows[1], "C4 1µF")
    s.text(415, 250, "+", size=11, fill=INK, weight="700")
    s.text(395, 250, "−", size=11, fill=INK, weight="700")
    comp(C(9), C(11), rows[2], "C7 1nF")
    s.text(495, 285, "−", size=11, fill=INK, weight="700")
    s.text(475, 285, "+", size=11, fill=INK, weight="700")
    comp(C(12), C(16), rows[0], "R5 10k")
    comp(C(14), C(16), rows[1], "C5 1µF")
    s.text(695, 250, "+", size=11, fill=INK, weight="700")
    s.text(675, 250, "−", size=11, fill=INK, weight="700")
    comp(C(16), C(18), rows[2], "C8 1nF")
    s.text(775, 285, "−", size=11, fill=INK, weight="700")
    s.text(755, 285, "+", size=11, fill=INK, weight="700")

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
    for col, text, color in ((7, "听筒触点 A", "#8e44ad"), (9, "CH1\nAUD_A", GREEN),
                             (14, "听筒触点 B", "#8e44ad"), (16, "CH2\nAUD_B", GREEN)):
        s.line(C(col), rows[4], C(col), 468, stroke=color, width=1.6)
        s.arrow(C(col), 468, C(col), 482, stroke=color, width=1.6)
        s.text(C(col), 505, text, size=12, fill=color)

    # 底部说明
    s.rect(L, 624, R - L, 34, fill="#fff8e1", stroke="#e0c97f", rx=5)
    s.text((L + R) / 2, 646,
           "顺序：① 只接 R6/R7/C6，测 BIAS=2.50V → ② 接 A 路 → ③ 接 B 路 → ④ 接手机/探头",
           size=13, anchor="middle")

    out = s.save(str(FIGS / "benchA-breadboard.svg"))
    from pin_dots import add_pin_dots
    add_pin_dots(out)
    return out


if __name__ == "__main__":
    print(circuit())
    print(breadboard())
