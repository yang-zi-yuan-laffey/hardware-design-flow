import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
if "PIC_4142" not in s:
    s = s.rstrip() + """

### M3 · 10 µF 平滑方案（PIC_4142）

- C9 换成 10 µF 电解后，50% 占空比（555，C1≈50nF，f≈2.9 kHz）→ **风扇转，70 mA** ✅
- 波形：栅极 3.7 Vpp 方波（高电平 ~47%）；漏极 0→1.9 V 锯齿（1.93 Vpp）→ 10 µF 还没完全平滑，有纹波/毛刺
- 结论：**SB-18 的“外部电容方案”成立**（C9 100nF → 10µF）
"""
    p.write_text(s, encoding="utf-8")
    print("recorded")
