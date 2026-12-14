import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\面包板测试计划.md")
s = p.read_text(encoding="utf-8")
s = s.replace("## 测试台 A · 音频前端（优先级最高）",
"""## 测试台 A · 音频前端（优先级最高）

> 图纸：`figs/benchA-schematic.svg`（电路图）、`figs/benchA-breadboard.svg`（面包板接线图），同名 PNG 可直接看。""")
s = s.rstrip() + """

---

## 图纸

| 图 | 文件 |
|---|---|
| 测试台 A 电路图 | `figs/benchA-schematic.svg` / `.png` |
| 测试台 A 面包板接线图 | `figs/benchA-breadboard.svg` / `.png` |

绘图工具：`tools/svgkit.py`（符号库）+ `tools/bench_a_svg.py`（本图）；SVG 转 PNG 用 Edge 无头截图。
"""
p.write_text(s, encoding="utf-8")
print("ok")
