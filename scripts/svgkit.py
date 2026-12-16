"""极简 SVG 绘图库：画电路图/接线图用，不依赖第三方库。

用法：
    s = SVG(1100, 640)
    s.line(0,0,100,100)
    s.text(50, 50, "hello")
    s.save("out.svg")
"""
from __future__ import annotations

from pathlib import Path

FONT = "Microsoft YaHei, PingFang SC, Arial, sans-serif"
INK = "#1a1a1a"
WIRE = "#1f5fa8"
RED = "#c0392b"
GREEN = "#1e8449"
GRAY = "#7f8c8d"
PAPER = "#ffffff"


def esc(t: str) -> str:
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


class SVG:
    def __init__(self, w: int, h: int, bg: str = PAPER):
        self.w, self.h = w, h
        self.bg = bg
        self.parts: list[str] = []

    # ---------- 基础图元 ----------
    def raw(self, s: str):
        self.parts.append(s)

    def line(self, x1, y1, x2, y2, stroke=WIRE, width=2.2, dash=None, cap="round"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
            f'stroke-width="{width}" stroke-linecap="{cap}"{d}/>')

    def poly(self, pts, stroke=WIRE, width=2.2, fill="none", close=False, dash=None):
        p = " ".join(f"{x},{y}" for x, y in pts)
        tag = "polygon" if close else "polyline"
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<{tag} points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-linejoin="round" stroke-linecap="round"{d}/>')

    def rect(self, x, y, w, h, fill="none", stroke=INK, width=1.5, rx=0, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{width}"{d}/>')

    def circle(self, cx, cy, r, fill="none", stroke=INK, width=1.5):
        self.parts.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def text(self, x, y, s, size=15, fill=INK, anchor="middle", weight="normal",
             family=FONT, rotate=None, lh=None):
        """简单多行文本：用 \n 分行"""
        lines = str(s).split("\n")
        lh = lh or size * 1.45
        tr = f' transform="rotate({rotate} {x} {y})"' if rotate is not None else ""
        spans = []
        for i, ln in enumerate(lines):
            dy = 0 if i == 0 else lh
            spans.append(
                f'<tspan x="{x}" dy="{dy}">{esc(ln)}</tspan>')
        self.parts.append(
            f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"{tr}>'
            + "".join(spans) + "</text>")

    def arrow(self, x1, y1, x2, y2, stroke=INK, width=2):
        """带箭头的线（箭头在 x2,y2 端）"""
        import math
        self.line(x1, y1, x2, y2, stroke=stroke, width=width)
        ang = math.atan2(y2 - y1, x2 - x1)
        L, W = 11, 5
        a1 = ang + math.pi - 0.45
        a2 = ang + math.pi + 0.45
        self.poly([(x2, y2),
                   (x2 + L * math.cos(a1), y2 + L * math.sin(a1)),
                   (x2 + L * math.cos(a2), y2 + L * math.sin(a2))],
                  stroke=stroke, width=1, fill=stroke, close=True)

    def save(self, path):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}">')
        bg = f'<rect width="{self.w}" height="{self.h}" fill="{self.bg}"/>'
        Path(path).write_text(head + bg + "".join(self.parts) + "</svg>", encoding="utf-8")
        return path


# ---------- 电路符号（都以中心/锚点定位） ----------
def resistor_v(s: SVG, x, ytop, ybot, label="", value="", side="left", color=INK):
    """竖直电阻：本体居中在 (x, (ytop+ybot)/2)"""
    mid = (ytop + ybot) / 2
    bh = 30                      # 本体高度
    s.line(x, ytop, x, mid - bh / 2, stroke=color)
    s.line(x, mid + bh / 2, x, ybot, stroke=color)
    s.rect(x - 7, mid - bh / 2, 14, bh, fill="#fff", stroke=color, rx=2)
    tx = x - 16 if side == "left" else x + 16
    anchor = "end" if side == "left" else "start"
    if label:
        s.text(tx, mid - 4, label, size=15, anchor=anchor, weight="600")
    if value:
        s.text(tx, mid + 14, value, size=13, anchor=anchor, fill="#444")


def resistor_h(s: SVG, xl, xr, y, label="", value="", above=True, color=INK):
    mid = (xl + xr) / 2
    bw = 30
    s.line(xl, y, mid - bw / 2, y, stroke=color)
    s.line(mid + bw / 2, y, xr, y, stroke=color)
    s.rect(mid - bw / 2, y - 7, bw, 14, fill="#fff", stroke=color, rx=2)
    if label:
        s.text(mid, y - 16 if above else y + 26, label, size=15, weight="600")
    if value:
        s.text(mid, y - 16 if above else y + 26, label, size=15, weight="600")


def cap_v(s: SVG, x, ytop, ybot, label="", value="", side="left", color=INK):
    """竖直电容：两片水平极板"""
    mid = (ytop + ybot) / 2
    gap = 7
    s.line(x, ytop, x, mid - gap / 2, stroke=color)
    s.line(x, mid + gap / 2, x, ybot, stroke=color)
    s.line(x - 16, mid - gap / 2, x + 16, mid - gap / 2, stroke=color, width=2.6)
    s.line(x - 16, mid + gap / 2, x + 16, mid + gap / 2, stroke=color, width=2.6)
    tx = x - 22 if side == "left" else x + 22
    anchor = "end" if side == "left" else "start"
    if label:
        s.text(tx, mid - 2, label, size=15, anchor=anchor, weight="600")
    if value:
        s.text(tx, mid + 16, value, size=13, anchor=anchor, fill="#444")


def cap_h(s: SVG, xl, xr, y, label="", value="", color=INK, above=True):
    """水平电容：两片竖直极板"""
    mid = (xl + xr) / 2
    gap = 7
    s.line(xl, y, mid - gap / 2, y, stroke=color)
    s.line(mid + gap / 2, y, xr, y, stroke=color)
    s.line(mid - gap / 2, y - 16, mid - gap / 2, y + 16, stroke=color, width=2.6)
    s.line(mid + gap / 2, y - 16, mid + gap / 2, y + 16, stroke=color, width=2.6)
    if label:
        s.text(mid + 2, y - 38 if above else y + 42, label, size=15, weight="600")
    if value:
        s.text(mid + 2, y - 20 if above else y + 58, value, size=13, fill="#444")


def gnd(s: SVG, x, y, color=INK):
    """接地符号：三横线"""
    s.line(x, y, x, y + 8, stroke=color)
    s.line(x - 12, y + 8, x + 12, y + 8, stroke=color, width=2.2)
    s.line(x - 8, y + 14, x + 8, y + 14, stroke=color, width=2.2)
    s.line(x - 4, y + 20, x + 4, y + 20, stroke=color, width=2.2)


def vcc(s: SVG, x, y, label="+5V", color=RED):
    """电源符号：竖线 + 横杠"""
    s.line(x, y, x, y - 14, stroke=color)
    s.line(x - 10, y - 14, x + 10, y - 14, stroke=color, width=2.6)
    s.text(x, y - 22, label, size=15, fill=color, weight="700")


def node(s: SVG, x, y, color=INK, r=4.2):
    s.circle(x, y, r, fill=color, stroke=color, width=1)


def port(s: SVG, x, y, label="", side="left", color=INK, sub=""):
    """端口标记：小方块 + 标签（宽度随文字自动调整）"""
    w = max(26, int(len(label) * 9 + 16))
    if side == "left":
        s.rect(x - w, y - 9, w, 18, fill="#eef5ff", stroke=color, rx=2)
        s.text(x - w / 2, y + 5, label, size=13, fill=color, weight="600")
        if sub:
            s.text(x - w / 2, y - 14, sub, size=11, fill=GRAY)
    else:
        s.rect(x, y - 9, w, 18, fill="#eef5ff", stroke=color, rx=2)
        s.text(x + w / 2, y + 5, label, size=13, fill=color, weight="600")
        if sub:
            s.text(x + w / 2, y - 14, sub, size=11, fill=GRAY)
