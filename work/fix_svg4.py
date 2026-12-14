import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\tools\bench_a_svg.py")
s = p.read_text(encoding="utf-8")
s = s.replace('        s.text(x, 188, str(i + 1), size=11, fill="#999")',
              '        s.text(x, 160, str(i + 1), size=11, fill="#999")')
s = s.replace('''    for col, name, color in ((5, "BIAS", RED), (9, "AUD_A", GREEN), (16, "AUD_B", GREEN)):
        s.text(C(col), 392, name, size=13, fill=color, weight="700")''',
'''    for col, name, color in ((5, "BIAS", RED), (9, "AUD_A", GREEN), (16, "AUD_B", GREEN)):
        s.rect(C(col) - 32, 378, 64, 20, fill="#f8f7f1", stroke="none")
        s.text(C(col), 392, name, size=13, fill=color, weight="700")''')
p.write_text(s, encoding="utf-8")
print("ok")
