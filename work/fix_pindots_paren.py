import pathlib, re
for sp in [r"D:\大肥鱼工作区\circuit\scripts\bench_a_svg.py",
           r"D:\大肥鱼工作区\circuit\scripts\moduleM1_breadboard_svg.py",
           r"D:\大肥鱼工作区\circuit\scripts\moduleM3_breadboard_svg.py"]:
    p = pathlib.Path(sp); s = p.read_text(encoding="utf-8")
    s2 = re.sub(r'(    out = s\.save\(str\(FIGS / "[^"]+")\)\n', r'\1)\n', s)
    if s2 != s:
        p.write_text(s2, encoding="utf-8"); print("fixed", p.name)
    else:
        for ln in s.splitlines():
            if "out = s.save" in ln: print(p.name, repr(ln))
