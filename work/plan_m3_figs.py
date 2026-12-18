import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\面包板测试计划.md")
s = p.read_text(encoding="utf-8")
s = s.replace("> - M3：`figs/moduleM3-fan.svg`",
              "> - M3：`figs/moduleM3-schematic.svg`（电路图）/ `figs/moduleM3-breadboard.svg`（面包板接线图）")
p.write_text(s, encoding="utf-8")
print("ok")
