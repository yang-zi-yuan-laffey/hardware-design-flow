import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
s = s.replace("| 4 | 带载 0.1 A | 待测 | — |",
              "| 4 | 带载（接风扇） | V5 = 5.012 V | ✅ 通过（≥ 4.75 V） |")
p.write_text(s, encoding="utf-8")
print("已记录第4项")
