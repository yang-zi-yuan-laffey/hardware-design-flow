import pathlib
specs = [
    r"D:\大肥鱼工作区\circuit\scripts\bench_a_svg.py",
    r"D:\大肥鱼工作区\circuit\scripts\moduleM1_breadboard_svg.py",
    r"D:\大肥鱼工作区\circuit\scripts\moduleM3_breadboard_svg.py",
]
for sp in specs:
    p = pathlib.Path(sp); s = p.read_text(encoding="utf-8")
    if "add_pin_dots" in s: continue
    old = '    return s.save(str(FIGS / '
    idx = s.rindex(old)
    line_end = s.index("\n", idx)
    line = s[idx:line_end]
    var = line.split("str(FIGS / ")[1].split(")")[0]
    new = f"    out = s.save(str(FIGS / {var})\n    from pin_dots import add_pin_dots\n    add_pin_dots(out)\n    return out"
    s = s[:idx] + new + s[line_end:]
    p.write_text(s, encoding="utf-8")
    print("patched", p.name, var)
