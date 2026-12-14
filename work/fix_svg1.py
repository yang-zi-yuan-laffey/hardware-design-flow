import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\tools\bench_a_svg.py")
s = p.read_text(encoding="utf-8")

# BIAS 说明移到轨上方左侧
s = s.replace('    s.text(205, y_bias + 24, "BIAS = 2.50 V（两路共用）", size=13, fill=RED, anchor="start", weight="600")',
              '    s.text(205, y_bias - 14, "BIAS = 2.50 V", size=13, fill=RED, anchor="start", weight="600")')

# 通道 B 整体右移 140，给 AUD_A 标签腾地方
s = s.replace('resistor_v(s, 620, y_bias, y, "R5", "10kΩ", side="left")', 'resistor_v(s, 760, y_bias, y, "R5", "10kΩ", side="left")')
s = s.replace('node(s, 620, y)', 'node(s, 760, y)')
s = s.replace('cap_h(s, 500, 620, y, "C5", "1µF")', 'cap_h(s, 640, 760, y, "C5", "1µF")')
s = s.replace('port(s, 500, y, "B", side="left")', 'port(s, 640, y, "B", side="left")')
s = s.replace('s.text(487, y - 34, "听筒触点 B", size=12, fill=GRAY)', 's.text(627, y - 34, "听筒触点 B", size=12, fill=GRAY)')
s = s.replace('cap_v(s, 620, y, 500, "C8", "1nF", side="right")', 'cap_v(s, 760, y, 500, "C8", "1nF", side="right")')
s = s.replace('gnd(s, 620, 500)', 'gnd(s, 760, 500)')
s = s.replace('s.text(652, y - 16, "AUD_B → CH2", size=14, fill=GREEN, anchor="start", weight="600")',
              's.text(792, y - 16, "AUD_B → CH2", size=14, fill=GREEN, anchor="start", weight="600")')
s = s.replace('s.line(205, y_bias, 690, y_bias)', 's.line(205, y_bias, 830, y_bias)')
# A 路标签位置
s = s.replace('s.text(452, y - 16, "AUD_A → CH1", size=14, fill=GREEN, anchor="start", weight="600")',
              's.text(436, y - 16, "AUD_A → CH1", size=14, fill=GREEN, anchor="start", weight="600")')
p.write_text(s, encoding="utf-8")
print("schematic layout fixed")
