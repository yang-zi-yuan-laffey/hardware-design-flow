import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
s = s.replace("| 2 | A 路底噪 | 待测（截图 10 V/div，无法读数） | — |",
              "| 2 | A 路底噪 | **≈ 153 mVpp**（50mV/div，含尖峰） | ❌ 超标（>30mVpp）待查 |")
s = s.replace("| 3 | B 路底噪 | 待测 | — |",
              "| 3 | B 路底噪 | **≈ 183 mVpp**（50mV/div，含尖峰） | ❌ 超标（>30mVpp）待查 |")
p.write_text(s, encoding="utf-8")
print("recorded")
