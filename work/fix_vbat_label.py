import pathlib
# 1) svgkit.port：按文字长度自动加宽
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\svgkit.py")
s = p.read_text(encoding="utf-8")
old = '''def port(s: SVG, x, y, label="", side="left", color=INK, sub=""):
    """端口标记：小方块 + 标签"""
    if side == "left":
        s.rect(x - 26, y - 9, 26, 18, fill="#eef5ff", stroke=color, rx=2)
        s.text(x - 13, y + 5, label, size=13, fill=color, weight="600")
        if sub:
            s.text(x - 13, y - 14, sub, size=11, fill=GRAY)
    else:
        s.rect(x, y - 9, 26, 18, fill="#eef5ff", stroke=color, rx=2)
        s.text(x + 13, y + 5, label, size=13, fill=color, weight="600")
        if sub:
            s.text(x + 13, y - 14, sub, size=11, fill=GRAY)'''
new = '''def port(s: SVG, x, y, label="", side="left", color=INK, sub=""):
    """端口标记：小方块 + 标签（宽度随文字自动调整）"""
    w = max(26, int(len(label) * 9 + 16))
    if side == "left":
        s.rect(x - w, y - 9, w, 18, fill="#eef5ff", stroke=color, rx=2)
        s.text(x - w / 2, y + 5, label, size=13, fill=color, weight="600")
        if sub:
            s.text(x - w / 2, y - 14, sub, size=11, fill=GRAY)
    else:
        s.rect(x, y - 9, w, 18, fill="#eef5ff", stroke=color, rx=2)
        s.text(x + w / 2, y + 5, label, size=13, fill=color, weight="600")
        if sub:
            s.text(x + w / 2, y - 14, sub, size=11, fill=GRAY)'''
if old in s:
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print("svgkit.port 已改为自适应宽度")

# 2) M1 接线图：VBAT 标清楚
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\moduleM1_breadboard_svg.py")
s = p.read_text(encoding="utf-8")
if "VBAT（顶轨）" not in s:
    s = s.replace('''    # ---- 节点名 ----
    for col, name, color in ((6, "VIN", WIRE), (19, "V5 5.0V", RED)):''',
'''    # ---- 节点名 ----
    s.text(C(1), 394, "VBAT（顶轨）", size=12, fill=RED, weight="700", anchor="start")
    for col, name, color in ((6, "VIN", WIRE), (19, "V5 5.0V", RED)):''')
    s = s.replace('"VBAT 3.7V 轨（可调电源 +，限流 100mA）"',
                  '"VBAT 轨 ＝ 可调电源 3.7V（+ 接顶轨，− 接底轨），限流 100mA"')
    p.write_text(s, encoding="utf-8")
    print("M1 接线图 VBAT 标注已加强")
