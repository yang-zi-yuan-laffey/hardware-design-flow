import json, pathlib
plan = json.loads(pathlib.Path(r"D:\大肥鱼工作区\circuit\work\eda\placement_plan.json").read_text())
pads = json.loads(pathlib.Path(r"D:\大肥鱼工作区\circuit\work\eda\pad_plan.json").read_text())
lines = ["# 4.2 布局 · 摆放结果（2026-12-19）", "", "- 板框 12×15 mm（BOARD_OUTLINE 已画），29 个元件 + 11 个接口焊盘全部在框内、互不重叠", "- 预览：`work/figs/pcb-layout-preview.png`（立创画布截图）", "", "| 位号 | x (mm) | y (mm, 从顶向下) | 旋转 |", "|---|---|---|---|"]
for d,(x,y,r) in sorted(plan.items()):
    lines.append(f"| {d} | {x} | {y} | {r} |")
lines += ["", "| 焊盘 | x | y |", "|---|---|---|"]
for k,(x,y) in pads.items():
    lines.append(f"| {k} | {x} | {y} |")
lines += ["", "说明：x 从左向右，y 从上向下（PCB 数据坐标 y 为负）；旋转 90 = 竖放。"]
pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\pcb-layout.md").write_text("\n".join(lines), encoding="utf-8")
print("ok")
