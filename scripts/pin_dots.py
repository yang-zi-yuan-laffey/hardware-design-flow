"""在面包板接线图 SVG 的孔位上加「与插孔同大、同心」的彩色圆点，标出导线/引线接入的孔。

用法：脚本生成 SVG 后调用 add_pin_dots(svg_path)。
孔位几何与三条面包板图一致：24 列 x 125..1045（步长 40），5 行 y 210/245/280/315/350。
"""
import re
from pathlib import Path

COLS = [125 + 40 * i for i in range(24)]
ROWS = [210, 245, 280, 315, 350]
R_HOLE = 3.4

HOLES = {(round(x), round(y)) for x in COLS for y in ROWS}


def _collect(svg_text):
    """从 <line> / <polyline> 的端点（含 polyline 顶点）里找出落在孔上的点，记下颜色。"""
    found = {}

    def add(x, y, color):
        key = (round(x), round(y))
        if key in HOLES and key not in found:
            found[key] = color

    for m in re.finditer(r'<line\s+x1="([\d.\-]+)"\s+y1="([\d.\-]+)"\s+x2="([\d.\-]+)"\s+y2="([\d.\-]+)"[^>]*?stroke="([^"]+)"', svg_text):
        x1, y1, x2, y2, st = m.groups()
        add(float(x1), float(y1), st)
        add(float(x2), float(y2), st)

    for m in re.finditer(r'<polyline\s+points="([^"]+)"[^>]*?stroke="([^"]+)"', svg_text):
        pts = m.group(1).split()
        st = m.group(2)
        for p in pts:
            xs, ys = p.split(",")
            add(float(xs), float(ys), st)

    return found


def add_pin_dots(svg_path):
    p = Path(svg_path)
    txt = p.read_text(encoding="utf-8")
    found = _collect(txt)
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="{R_HOLE}" fill="{c}" stroke="none"/>'
        for (x, y), c in sorted(found.items())
    )
    if dots:
        txt = txt.replace("</svg>", dots + "</svg>")
        p.write_text(txt, encoding="utf-8")
    return len(found)


if __name__ == "__main__":
    import sys
    for a in sys.argv[1:]:
        print(a, add_pin_dots(a))
