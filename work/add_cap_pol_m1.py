import pathlib

# --- M1 面包板图：补电容极性 ---
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM1_breadboard_svg.py")
s = p.read_text(encoding="utf-8")
if "C1 10µF 极性" not in s:
    s = s.replace('    comp(C(4), C(6), 315, "C1 10µF")',
'''    comp(C(4), C(6), 315, "C1 10µF")
    # C1 10µF 极性：+ 接 VIN（第6列），− 接 GND（第4列）
    s.text(320, 301, "+", size=13, fill=INK, weight="700")
    s.text(250, 301, "−", size=13, fill=INK, weight="700")''')
    s = s.replace('    comp(C(19), C(21), 210, "C2 10µF")\n    comp(C(19), C(21), 245, "C3 1µF")\n    comp(C(19), C(21), 280, "C10 100nF")',
'''    comp(C(19), C(21), 210, "C2 10µF")
    comp(C(19), C(21), 245, "C3 1µF")
    comp(C(19), C(21), 280, "C10 100nF")
    # 输出电容极性：+ 接 V5（第19列），− 接 GND（第21列）
    for yy in (210, 245, 280):
        s.text(415, yy - 14, "+", size=13, fill=INK, weight="700")
        s.text(475, yy - 14, "−", size=13, fill=INK, weight="700")''')
    p.write_text(s, encoding="utf-8")
    print("M1 breadboard polarity added")

# --- M1 电路图：C1 符号加 +/−，文本电容补说明 ---
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\bench_m1m3_svg.py")
s = p.read_text(encoding="utf-8")
if "C1 极性" not in s:
    s = s.replace('    cap_v(s, 420, y + 30, y + 80, "C1", "10µF", side="right")',
'''    cap_v(s, 420, y + 30, y + 80, "C1", "10µF", side="right")
    # C1 极性（+ 接 VIN，− 接 GND）
    s.text(398, y + 50, "+", size=13, fill=INK, weight="700")
    s.text(398, y + 72, "−", size=13, fill=INK, weight="700")''')
    s = s.replace('    s.text(730, y + 50, "C10 100nF", size=11, fill=GRAY, anchor="start")',
'''    s.text(730, y + 50, "C10 100nF", size=11, fill=GRAY, anchor="start")
    s.text(730, y + 68, "极性：+ 接 V5，− 接 GND", size=10, fill=GRAY, anchor="start")''')
    p.write_text(s, encoding="utf-8")
    print("M1 schematic polarity added")
