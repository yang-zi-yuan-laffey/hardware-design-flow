import json, pathlib
res = json.loads(pathlib.Path(r"D:\大肥鱼工作区\circuit\work\eda\pack_result.json").read_text())
fixed = {"U1":[3.55,9.3,0],"C11":[5.95,8.4,90],"R10":[5.95,10.2,90],"Q2":[8.9,9.1,0],"D1":[8.9,11.45,0],"C9":[11.42,9.9,90],"R8":[8.3,12.7,0],"R9":[10.1,12.7,0]}
allp = dict(res); allp.update(fixed)
lines = ["# 4.2 布局（v2 · 2026-12-19 按反馈重排）","","- 目标间距 0.25 mm；DRC 间距错误 0 个（剩余 80 Connection Error 是未布线、1 Netlist Error 是 J1–J4 连接器改焊盘，均符合预期）","- 丝印位号字号 45 → 18","","| 位号 | x (mm) | y (mm, 向下) | 旋转 |","|---|---|---|---|"]
for d,v in sorted(allp.items()):
    lines.append(f"| {d} | {v[0]} | {v[1]} | {v[2]} |")
pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\pcb-layout.md").write_text("\n".join(lines), encoding="utf-8")
print("ok", len(allp))
