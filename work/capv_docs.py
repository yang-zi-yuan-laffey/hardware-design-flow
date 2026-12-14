import pathlib
root = pathlib.Path(r"D:\大肥鱼工作区\circuit")
p = root/"fan-board/work/器件编号对照.md"
s = p.read_text(encoding="utf-8")
s = s.replace("| C2 | 10µF 25V | C15850 | 0805 | 基础 |", "| C1,C2 | 10µF 10V | C19702 | 0603 | 基础 |")
s = s.replace("| C1 | 10µF 10V | C19702 | 0603 | 基础 |", "| C1,C2 | 10µF 10V | C19702 | 0603 | 基础 |")
s = s.replace("| C3,C4,C5 | 1µF 50V | C15849 | 0603 | 基础 |", "| C3,C4,C5 | 1µF 16V | C89188 | 0603 | 扩展 |")
s = s.replace("| C3,C4,C5 | 1µF 50V | C15849 | 0603 | 基础 |\n", "")
# 若原文写的是别的形式，直接按位号列表重建 C 行
import re
s = re.sub(r"\| C3,C4,C5 \|[^\n]*\n", "| C3,C4,C5 | 1µF 16V | C89188 | 0603 | 扩展 |\n", s)
if "C89188" not in s:
    s = s.replace("统计：", "| C3,C4,C5 | 1µF 16V | C89188 | 0603 | 扩展 |\n\n统计：")
p.write_text(s, encoding="utf-8")

# 台账
p = root/"台账.md"; s = p.read_text(encoding="utf-8")
row = "| D-10 | 2026-12-14 | 电容耐压下调：C2 25V→10V、C3–C5 50V→16V | 实测网络最高 5V，10V/16V 均有 2–3 倍余量；C9 保持，因其在斩波节点 |\n"
if "D-10" not in s:
    s = s.rstrip() + "\n" + row
p.write_text(s, encoding="utf-8")
print("ok")
