import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\面包板测试计划.md")
s = p.read_text(encoding="utf-8")
s = s.replace("> 模块间**不共用电源**", """> 图纸：`figs/moduleM1-power.svg`（M1）、`figs/benchA-schematic.svg`（M2）、`figs/moduleM3-fan.svg`（M3）

> 模块间**不共用电源**""")
p.write_text(s, encoding="utf-8")
print("ok")
