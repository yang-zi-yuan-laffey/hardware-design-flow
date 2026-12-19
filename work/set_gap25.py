import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\work\pack_layout.py")
s = p.read_text(encoding="utf-8")
s = s.replace("GAP = 0.30", "GAP = 0.25")
p.write_text(s, encoding="utf-8")
