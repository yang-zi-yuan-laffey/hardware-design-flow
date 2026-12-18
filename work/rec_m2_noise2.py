import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
add = """
### 底噪测量受探头地线拾取影响（2026-12-18）

- AUD_A（5ms/div, 50mV/div）≈ 165 mVpp
- 探头对地（tip+夹都接 GND）≈ **272 mVpp** —— 比 AUD_A 还大
- 结论：测到的"底噪"主要是**测量系统拾取**（1× 探头 + 长鳄鱼夹地线形成环路），不是电路噪声
- 下一步：用接地弹簧/短地线重测本底，再测 AUD_A/B
"""
if "探头对地" not in s:
    s = s.rstrip() + add
    p.write_text(s, encoding="utf-8")
    print("noted")
