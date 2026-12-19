import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\state.yaml")
s = p.read_text(encoding="utf-8")
s = s.replace('    "4.1 布局规划": in_progress # work/布局规划.md 已出，待用户确认规则表',
              '    "4.1 布局规划": done   # work/布局规划.md 已确认')
s = s.replace('    "4.2 布局": todo',
              '    "4.2 布局": in_progress # 已建 Board3 关联+importChanges 导入 33 件；但原理图料号/封装与 BOM 不一致（0603 vs 0402 等），需先同步')
s = s.replace("next_action: 4.1 布局规划已出（work/布局规划.md）→ 待用户确认规则表 → 4.2 布局",
              "next_action: 4.2 布局 — 先同步原理图器件（0402、C9 10µF、C2/C3–C5、F1、L1、J1–J4）再摆件")
p.write_text(s, encoding="utf-8")
print("state ok")
