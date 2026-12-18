"""M3 · 风扇驱动完整电路图：NE555 定时（引脚 1–8 全部画出）+ 功率级。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svgkit import (SVG, INK, WIRE, RED, GREEN, GRAY, resistor_v, resistor_h,
                    cap_v, gnd, vcc, node)

FIGS = Path(__file__).resolve().parents[1] / "fan-board/work/figs"


def m3_schematic():
    s = SVG(1180, 640)
    s.text(590, 36, "M3 · 风扇驱动（NE555 20 kHz → Q2 → 风扇）", size=24, weight="700")
    s.text(590, 60, "NE555 无稳态 20 kHz 50% · Q2 低边斩波 · D1 续流 · 位号为测试台编号",
           size=13, fill=GRAY)

    # +5V 轨
    s.line(60, 95, 760, 95, stroke=RED, width=2.2)
    vcc(s, 110, 95, "+5V")

    # NE555 方框
    bx0, bx1, by0, by1 = 120, 285, 170, 420
    s.rect(bx0, by0, bx1 - bx0, by1 - by0, fill="#fff", stroke=INK, rx=4, width=1.8)
    s.text((bx0 + bx1) / 2, (by0 + by1) / 2 + 4, "NE555", size=18, weight="700")

    # 引脚标注：顶部 8、4；底部 1、5；左侧 7、2、6；右侧 3
    for x, num, nm in ((160, "8", "VCC"), (245, "4", "RESET")):
        s.text(x + 10, by0 - 8, num, size=12, weight="700", anchor="start")
        s.text(x, by0 + 20, nm, size=10, fill=GRAY)
    for x, num, nm in ((160, "1", "GND"), (245, "5", "CV")):
        s.text(x + 10, by1 + 16, num, size=12, weight="700", anchor="start")
        s.text(x, by1 - 10, nm, size=10, fill=GRAY)
    for y, num, nm in ((230, "7", "DISCH"), (310, "2", "TRIG"), (380, "6", "THRES")):
        s.text(bx0 - 8, y - 3, num, size=12, weight="700", anchor="end")
        s.text(bx0 + 8, y + 4, nm, size=10, fill=GRAY, anchor="start")
    s.text(bx1 + 8, 300, "3", size=12, weight="700", anchor="start")
    s.text(bx1 - 8, 314, "OUT", size=10, fill=GRAY, anchor="end")

    # pin8 / pin4 → +5V
    s.line(160, by0, 160, 95, stroke=RED)
    s.line(245, by0, 245, 95, stroke=RED)

    # pin1 → GND
    s.line(160, by1, 160, 500)
    gnd(s, 160, 500)

    # pin5 → C2 10nF → GND
    cap_v(s, 245, by1, 470, "C2", "10nF", side="right")
    gnd(s, 245, 470)
    s.text(223, 438, "+", size=12, weight="700")
    s.text(223, 456, "−", size=12, weight="700")

    # pin7 → 节点；R1 上到 +5V，R2 下到 pin2
    s.line(bx0, 230, 70, 230)
    node(s, 70, 230)
    resistor_v(s, 70, 95, 190, "R1", "1kΩ", side="left")
    s.line(70, 190, 70, 230)
    resistor_v(s, 70, 230, 310, "R2", "4.7kΩ", side="left")
    s.line(70, 310, bx0, 310)
    node(s, 70, 310)

    # pin6 → 节点（与 pin2 相连）+ C1 → GND
    s.line(bx0, 380, 40, 380)
    s.line(40, 380, 40, 310)
    s.line(40, 310, 70, 310)
    node(s, 40, 310)
    cap_v(s, 40, 380, 470, "C1", "6.8nF", side="right")
    gnd(s, 40, 470)
    s.text(18, 420, "+", size=12, weight="700")
    s.text(18, 448, "−", size=12, weight="700")

    # C3 电源去耦
    s.line(430, 95, 430, 110, stroke=RED)
    cap_v(s, 430, 110, 180, "C3", "100nF", side="right")
    gnd(s, 430, 180)
    s.text(408, 138, "+", size=12, weight="700")
    s.text(408, 156, "−", size=12, weight="700")

    # pin3 → R8 → 栅极节点 → R9 → GND
    s.line(bx1, 310, 350, 310)
    resistor_h(s, 350, 450, 310, "R8", "100Ω")
    s.line(450, 310, 540, 310)
    node(s, 520, 310)
    resistor_v(s, 520, 310, 400, "R9", "10kΩ", side="left")
    gnd(s, 520, 400)

    # Q2（G 左、D 上、S 下）
    s.rect(540, 278, 90, 64, fill="#fff", stroke=INK, rx=4, width=1.8)
    s.text(585, 300, "Q2", size=14, weight="700")
    s.text(585, 322, "AO3400A", size=11, fill=GRAY)
    s.text(548, 306, "G", size=11, fill=GRAY)
    s.text(596, 272, "D", size=11, fill=GRAY, anchor="start")
    s.text(596, 358, "S", size=11, fill=GRAY, anchor="start")

    # 漏极 → 风扇 −
    s.line(585, 278, 585, 230)
    s.line(585, 230, 640, 230)

    # 源极 → GND
    s.line(585, 342, 585, 400)
    gnd(s, 585, 400)

    # 风扇
    s.rect(640, 150, 160, 80, fill="#eef7ee", stroke=GREEN, rx=6, width=2)
    s.text(720, 196, "风扇 5V", size=14, fill=GREEN, weight="600")
    s.text(650, 172, "+", size=14, fill=GRAY)
    s.text(650, 226, "−", size=14, fill=GRAY)
    s.line(720, 150, 720, 95, stroke=RED)

    # D1 / C9 跨接风扇
    s.line(800, 160, 980, 160)
    s.line(800, 220, 980, 220)
    for x, name, sub in ((860, "D1", "1N5819"), (950, "C9", "100nF")):
        s.line(x, 160, x, 178)
        s.line(x, 202, x, 220)
        s.rect(x - 9, 178, 18, 24, fill="#fff", stroke=INK, rx=3)
        s.text(x + 14, 190, name, size=12, weight="600", anchor="start")
        s.text(x + 14, 206, sub, size=10, fill=GRAY, anchor="start")
    s.text(860, 150, "阴极→+5V", size=10, fill=GRAY)
    # C9 极性（+ 在上方 +5V 侧）
    s.text(932, 180, "+", size=12, weight="700")
    s.text(932, 206, "−", size=12, weight="700")

    # 说明
    s.rect(60, 520, 1060, 90, fill="#f3f6fb", stroke="#9db4d0", rx=8)
    rows = [
        "f = 1.44 / ((R1 + 2R2)·C1) = 1.44 / (10.4k × 6.8n) ≈ 20.4 kHz，占空比 ≈ 50%",
        "pin2 与 pin6 相连；pin4、pin8 接 +5V；pin1 接 GND；pin5 经 C2 10nF 接 GND",
        "先不接风扇，看 pin3（0–5V、20kHz）→ 接风扇 50% 看转速 → 栅极直接 5V 测 100% 对比",
    ]
    for i, t in enumerate(rows):
        s.text(82, 548 + i * 24, t, size=12, anchor="start")

    return s.save(str(FIGS / "moduleM3-schematic.svg"))


if __name__ == "__main__":
    print(m3_schematic())
