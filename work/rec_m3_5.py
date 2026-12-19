import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
if "★3 100%" not in s and "C9=10µF 时 100%" not in s:
    s = s.rstrip() + "\n- C9=10µF 时 100%（栅极直连 5V）→ **80 mA，满速** ✅（和 50% 的 70 mA / 低速对照）\n"
    p.write_text(s, encoding="utf-8")
    print("ok")
