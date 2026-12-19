import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\state.yaml")
s = p.read_text(encoding="utf-8")
s = s.replace('    "4.1 布局规划": todo', '    "4.1 布局规划": in_progress # work/布局规划.md 已出，待用户确认规则表')
s = s.replace("next_action: 3.5 面包板完成 → 下一步 4.1 布局规划（PCB）",
              "next_action: 4.1 布局规划已出（work/布局规划.md）→ 待用户确认规则表 → 4.2 布局")
p.write_text(s, encoding="utf-8")
print("state updated")
