"""M1 电源模块 / M3 风扇驱动 的电路图（框图风格，接线以文字表为准）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svgkit import SVG, INK, WIRE, RED, GREEN, GRAY, cap_v, gnd, node, port, resistor_v, resistor_h

FIGS = Path(__file__).resolve().parents[1] / "fan-board/work/figs"


def box(s, x, y, w, h, title, sub="", fill="#eef5ff", stroke=INK):
    s.rect(x, y, w, h, fill=fill, stroke=stroke, rx=6, width=2)
    s.text(x + w / 2, y + h / 2 - (8 if sub else 0), title, size=14, weight="700")
    if sub:
        s.text(x + w / 2, y + h / 2 + 12, sub, size=11, fill=GRAY)


def m1():
    s = SVG(1100, 490)
    s.text(550, 36, "M1 · 电源模块（反接保护 + 5V 升压）", size=23, weight="700")
    s.text(550, 60, "面包板用现成 3.7V 升压模块，短接 A-B 选 5V", size=13, fill=GRAY)

    y = 200
    s.text(60, y - 48, "3.7V 输入", size=13, weight="600", anchor="start")
    s.text(60, y - 28, "可调电源 限流100mA", size=11, fill=GRAY, anchor="start")
    port(s, 150, y, "VBAT", side="left")
    s.line(150, y, 180, y)

    # F1
    s.rect(180, y - 12, 64, 24, fill="#fff", stroke=INK, rx=3)
    s.text(212, y - 20, "F1 PTC 0.5A", size=12)
    s.text(212, y + 30, "没有 → 跳线短接", size=10, fill=RED)

    # Q1 P-MOS 方框
    s.line(244, y, 280, y)
    s.rect(280, y - 32, 90, 64, fill="#fff", stroke=INK, rx=4, width=1.8)
    s.text(325, y - 6, "Q1", size=14, weight="700")
    s.text(325, y + 14, "AO3401A", size=11, fill=GRAY)
    s.text(292, y - 20, "D", size=11, fill=GRAY)
    s.text(352, y - 20, "S", size=11, fill=GRAY)
    s.text(325, y + 40, "G", size=11, fill=GRAY)

    # 栅极下拉
    s.line(325, y + 32, 325, y + 52)
    resistor_v(s, 325, y + 52, y + 100, "R1", "100kΩ", side="right")
    gnd(s, 325, y + 100)

    # 源极 → VIN
    s.line(370, y, 430, y)
    node(s, 420, y)
    s.text(395, y - 16, "VIN", size=13, fill=WIRE, weight="600")
    # C1
    s.line(420, y, 420, y + 30)
    cap_v(s, 420, y + 30, y + 80, "C1", "10µF", side="right")
    # C1 极性（+ 接 VIN，− 接 GND）
    s.text(398, y + 50, "+", size=13, fill=INK, weight="700")
    s.text(398, y + 72, "−", size=13, fill=INK, weight="700")
    gnd(s, 420, y + 80)

    # 模块
    s.line(430, y, 470, y)
    s.rect(470, y - 60, 190, 120, fill="#fffbe6", stroke="#c9a227", rx=6, width=2)
    s.text(565, y - 34, "升压模块", size=15, weight="700")
    s.text(565, y - 12, "3.7V → 5V", size=12, fill=GRAY)
    s.text(565, y + 12, "短接 A-B 选 5V", size=12, fill=RED, weight="600")
    s.text(565, y + 36, "IN+ IN− OUT+ OUT−", size=11, fill=GRAY)

    # OUT+ → V5
    s.line(660, y, 720, y)
    node(s, 710, y)
    s.text(685, y - 16, "V5", size=13, fill=WIRE, weight="600")
    s.text(730, y - 6, "输出电容", size=12, anchor="start")
    s.text(730, y + 14, "C2 10µF", size=11, fill=GRAY, anchor="start")
    s.text(730, y + 32, "C3 1µF", size=11, fill=GRAY, anchor="start")
    s.text(730, y + 50, "C10 100nF", size=11, fill=GRAY, anchor="start")
    s.text(730, y + 68, "极性：+ 接 V5，− 接 GND", size=10, fill=GRAY, anchor="start")

    # 说明
    s.rect(60, 356, 980, 104, fill="#f3f6fb", stroke="#9db4d0", rx=8)
    for i, t in enumerate([
        "① 先空载测模块：3.7V 供电 → OUT+ 应为 5.0V（确认 A-B 短接）",
        "② 接 PTC 与 P-MOS，量 VIN 与 VBAT 差值，应 < 50mV",
        "③ 反接测试：电源反接、限流 50mA → 电流 ≈0，V5 = 0",
        "④ 带载 0.1A（50Ω 或风扇）→ V5 ≥ 4.75V；纹波 < 100mVpp",
    ]):
        s.text(82, 384 + i * 22, t, size=12, anchor="start")
    return s.save(str(FIGS / "moduleM1-power.svg"))


def m3():
    s = SVG(1100, 560)
    s.text(550, 36, "M3 · 风扇驱动（NE555 产生 20kHz 斩波）", size=23, weight="700")
    s.text(550, 60, "NE555 完整接法见计划文档引脚表；本图画功率部分", size=13, fill=GRAY)

    # 555 输出
    box(s, 60, 300, 150, 70, "NE555", "pin3 OUT", fill="#f0f7ff")
    s.line(210, 335, 250, 335)
    s.text(232, 352, "20kHz 50%", size=11, fill=GRAY)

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
    s.line(505, 290, 505, 230)
    s.line(505, 230, 520, 230)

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
    for x, name, sub in ((680, "D1", "1N5819"), (770, "C9", "100nF")):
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


if __name__ == "__main__":
    print(m1())
    print(m3())
