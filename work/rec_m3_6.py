import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
if "16 kHz" not in s:
    s = s.rstrip() + "\n- C1 换回 6.8 nF（实测 8.6 nF → f ≈ 16 kHz）、C9=10µF：50% → **转，73 mA**（100% 80 mA）\n"
    p.write_text(s, encoding="utf-8")
    print("ok")
