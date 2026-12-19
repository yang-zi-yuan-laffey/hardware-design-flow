import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\work\pack_layout.py")
s = p.read_text(encoding="utf-8")
s = s.replace('"R10": (5.95, 10.0, 90),', '"R10": (5.95, 10.2, 90),')
s = s.replace('"D1": (8.6, 11.45),', '"D1": (8.9, 11.45),')
s = s.replace('"C9": (11.15, 11.45, 90),', '"C9": (11.5, 9.9, 90),')
s = s.replace('ZB = (4.5, 1.1, 11.8, 7.1)', 'ZB = (4.4, 1.1, 11.8, 7.2)')
s = s.replace('"B": ["L1","F1","Q1","D2","U2","C1","C10","C2","C3","R2","R3","R1"]', '"B": ["U2","Q1","D2","L1","F1","C1","C10","C2","C3","R2","R3","R1"]')
p.write_text(s, encoding="utf-8")
