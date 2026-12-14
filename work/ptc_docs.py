import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\器件编号对照.md")
s = p.read_text(encoding="utf-8")
s = s.replace("| F1 | ASMD1206-050-33V (PTC 0.5A) | C9900013173 | 1206 | 扩展 |",
              "| F1 | 0603L050YR (PTC 0.5A 6V) | C207015 | 0603 | 扩展 |")
p.write_text(s, encoding="utf-8")

# 台账记一笔
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\台账.md")
s = p.read_text(encoding="utf-8")
row = "| D-09 | 2026-12-14 | PTC 0.5A 33V/1206 → 6V/0603 | F1 在 VBAT 侧，最高 4.35V；33V 是浪费，小封装更省地方 |\n"
if "D-09" not in s:
    s = s.rstrip() + "\n" + row
p.write_text(s, encoding="utf-8")
print("ok")
