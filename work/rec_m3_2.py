import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
if "起转后切" not in s:
    s = s.rstrip() + "\n| — | 100% 起转后切到 555（1.4 kHz、50%） | **立刻停转** | ❌ 风扇不吃 50% 斩波 |\n"
    p.write_text(s, encoding="utf-8")
    print("ok")
