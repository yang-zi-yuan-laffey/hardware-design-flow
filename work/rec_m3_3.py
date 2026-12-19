import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
if "PIC_7545" not in s:
    s = s.rstrip() + """

### M3 波形（PIC_7545，200 µs/div）

- CH2（方波，栅极）：3.8 Vpp —— 555 输出高电平 ≈3.8 V（正常）
- CH1（斜坡，漏极）：0→2.8 V 缓升，再垂直下降
- 周期 ≈ 1.5 格 = 300 µs → **f ≈ 3.3 kHz**（C1 换 100nF 后预期 1.38 kHz，待确认）
- 漏极"高"只占 ~32% 周期（栅极高 ~56%），且上升被 C9 100nF + 堵转风扇拉慢 → 风扇平均电压很低
"""
    p.write_text(s, encoding="utf-8")
    print("recorded")
