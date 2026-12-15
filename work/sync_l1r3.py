import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\器件编号对照.md")
s = p.read_text(encoding="utf-8")
s = s.replace("| L1 | GXNR3015S2R2MT (2.2µH 1.28A) | C52196373 | 3×3mm | 扩展 |",
              "| L1 | PIM201610S2R2MBCA (2.2µH, Isat 3.0A) | 待填 | 2016 (2.0×1.6×1.0) | 扩展 |")
s = s.replace("| R3 | 13.7kΩ 1% | C22793 | 0603 | 扩展 |",
              "| R3 | 13.7kΩ 1% | 待填 | 0402 | 扩展 |")
p.write_text(s, encoding="utf-8")
print("对照表已更新")

# 台账记一笔
p2 = pathlib.Path(r"D:\大肥鱼工作区\circuit\台账.md")
s2 = p2.read_text(encoding="utf-8")
row = "| D-11 | 2026-12-15 | L1 换 PIM201610S2R2MBCA（2016 一体成型，Isat 3.0A）；R3 改 0402 | 体积更小且余量充足；用户已购 0402 的 13.7k |\n"
if "D-11" not in s2:
    s2 = s2.rstrip() + "\n" + row
p2.write_text(s2, encoding="utf-8")
print("台账已记")
