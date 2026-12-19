import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
if "M3" not in s:
    s = s.rstrip() + """

## M3 风扇驱动（进行中）

| # | 项 | 实测 | 判定 |
|---|---|---|---|
| 1 | 555 pin3 方波 | 有方波 | ✅ |
| 2 | 20 kHz、50% 占空比带风扇 | **不转，4 mA** | ❌（SB-18 命中） |
| 3 | 栅极直连 5V（100%） | **正常转，80 mA** | ✅ 功率级/接线正常 |
| — | 降频：C1 换 100nF（≈1.38 kHz）50% | **仍不转，4 mA** | ❌ 降频无效 |
"""
    p.write_text(s, encoding="utf-8")
    print("recorded")
