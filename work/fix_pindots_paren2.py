import pathlib
for sp, name in [(r"D:\大肥鱼工作区\circuit\scripts\bench_a_svg.py","benchA-breadboard.svg"),
                 (r"D:\大肥鱼工作区\circuit\scripts\moduleM1_breadboard_svg.py","moduleM1-breadboard.svg"),
                 (r"D:\大肥鱼工作区\circuit\scripts\moduleM3_breadboard_svg.py","moduleM3-breadboard.svg")]:
    p=pathlib.Path(sp); s=p.read_text(encoding="utf-8")
    bad=f'out = s.save(str(FIGS / "{name}")\n'
    good=f'out = s.save(str(FIGS / "{name}"))\n'
    if bad in s:
        s=s.replace(bad, good); p.write_text(s, encoding="utf-8"); print("fixed", p.name)
    else:
        print("pattern not found in", p.name)
