import pathlib

# 1) SKILL.md 加作图约定
for pth in [r"D:\大肥鱼工作区\circuit\SKILL.md",
            r"C:\Users\28065\.dsh\skills\hardware-design-flow\SKILL.md"]:
    p = pathlib.Path(pth)
    s = p.read_text(encoding="utf-8")
    if "作图约定" not in s:
        anchor = "## 仿真 vs 实测的边界（必须说清）"
        add = """## 作图约定（硬性）

- 给用户看的**电路图、面包板接线图一律用 SVG 生成**（`scripts/svgkit.py`，样例：`bench_a_svg.py`、`bench_m1m3_svg.py`、`moduleM1_breadboard_svg.py`），再转 PNG 给用户看
- **不要用 ASCII 框图 / 代码块画电路**——用户明确说过不直观、不好看
- 图里要有：位号与元件值、节点名、面包板的列号/行、测量点与判据

"""
        s = s.replace(anchor, add + anchor)
        p.write_text(s, encoding="utf-8")
        print("已加作图约定:", pth)

# 2) 计划文档：替换 ASCII 接线图为 figure 引用
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\面包板测试计划.md")
s = p.read_text(encoding="utf-8")
s = s.replace("""```
电源 3.7V ── F1 ── Q1.D ┐
                        │(P-MOS)
                        Q1.S ── VIN ── 模块 IN+
                 Q1.G ── R1 ── GND          IN- ── GND
                                            OUT+ ── V5
                                            OUT- ── GND
```""",
"""接线图：
- 电路图：`figs/moduleM1-power.svg` / `.png`
- 面包板接线图：`figs/moduleM1-breadboard.svg` / `.png`""")
s = s.replace("""```
pin8 VCC ─ 5V        pin1 ─ GND
pin4 RESET ─ 5V      pin5 ─ 10nF ─ GND
pin2+pin6 相连 ─ C 6.8nF ─ GND
pin7 ─ R1 1k ─ 5V
pin7 ─ R2 4.7k ─ pin6
pin3 OUT ─ R8 100Ω ─ Q2 栅极
```""",
"""| 555 引脚 | 接到 |
|---|---|
| pin 1 | GND |
| pin 2 + pin 6 | 相连，接 C 6.8nF 到 GND |
| pin 3 | R8 100Ω → Q2 栅极 |
| pin 4 | 5V |
| pin 5 | 10nF → GND |
| pin 7 | R1 1k → 5V；R2 4.7k → pin 6 |
| pin 8 | 5V |""")
s = s.replace("""```
V5 ──┬── 风扇 + ──┬── D1 阴极
     │            └── C9 100nF ── 风扇 −
     └── 风扇 − ── Q2 漏极
                    Q2 源极 ── GND
                    Q2 栅极 ── R8 100Ω ── 555 pin3
                                  R9 10k ── GND
```""",
"""接线图：`figs/moduleM3-fan.svg` / `.png`""")
p.write_text(s, encoding="utf-8")
print("计划文档 ASCII 已替换")
