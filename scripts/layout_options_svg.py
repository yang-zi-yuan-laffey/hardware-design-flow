"""4.2 布局示意（三选一）· 不改 PCB，仅示意图。"""
import subprocess
from pathlib import Path

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUT = Path(__file__).resolve().parents[1] / "fan-board/work/figs"

S = 33  # px per mm
BW, BH = 12 * S, 15 * S

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;")

def panel(ox, oy, title, subtitle, pads, blocks, labels):
    out = []
    out.append(f'<text x="{ox + BW/2}" y="{oy - 42}" text-anchor="middle" font-size="20" font-weight="700" fill="#111">{esc(title)}</text>')
    out.append(f'<text x="{ox + BW/2}" y="{oy - 20}" text-anchor="middle" font-size="12" fill="#666">{esc(subtitle)}</text>')
    out.append(f'<rect x="{ox}" y="{oy}" width="{BW}" height="{BH}" rx="6" fill="#fdfcf7" stroke="#333" stroke-width="2"/>')
    # grid 1mm
    for i in range(1, 12):
        out.append(f'<line x1="{ox+i*S}" y1="{oy}" x2="{ox+i*S}" y2="{oy+BH}" stroke="#e8e4d8" stroke-width="1"/>')
    for i in range(1, 15):
        out.append(f'<line x1="{ox}" y1="{oy+i*S}" x2="{ox+BW}" y2="{oy+i*S}" stroke="#e8e4d8" stroke-width="1"/>')
    for b in blocks:
        x0, y0, x1, y1, name, sub, fill, stroke = b
        out.append(f'<rect x="{ox+x0*S}" y="{oy+y0*S}" width="{(x1-x0)*S}" height="{(y1-y0)*S}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        cy = oy + (y0 + y1) / 2 * S
        out.append(f'<text x="{ox+(x0+x1)/2*S}" y="{cy-4}" text-anchor="middle" font-size="14" font-weight="700" fill="{stroke}">{esc(name)}</text>')
        if sub:
            out.append(f'<text x="{ox+(x0+x1)/2*S}" y="{cy+14}" text-anchor="middle" font-size="10.5" fill="#444">{esc(sub)}</text>')
    for p in pads:
        x, y, t = p
        out.append(f'<circle cx="{ox+x*S}" cy="{oy+y*S}" r="{0.5*S}" fill="#d32f2f" stroke="#7f0000" stroke-width="1"/>')
        out.append(f'<text x="{ox+x*S}" y="{oy+y*S+3.5}" text-anchor="middle" font-size="9" fill="#fff" font-weight="700">{esc(t)}</text>')
    for (x, y, t, col) in labels:
        out.append(f'<text x="{ox+x*S}" y="{oy+y*S}" font-size="11" fill="{col}">{esc(t)}</text>')
    return "\n".join(out)

# ---------------- 公共：接口焊盘 ----------------
PADS_TOP = [(1.4, 1.0, "A"), (2.7, 1.0, "B"), (9.1, 1.0, "VBAT"), (10.4, 1.0, "GND")]
PADS_BOT = [(1.4, 14.2, "V5"), (2.7, 14.2, "FAN_M"), (4.0, 14.2, "TACH"),
            (6.6, 14.2, "GND"), (7.9, 14.2, "SWIO"), (9.2, 14.2, "TX"), (10.5, 14.2, "RX")]

AUDIO = ("#e8f5e9", "#2e7d32")
BOOST = ("#fff3e0", "#e65100")
MCU = ("#e3f2fd", "#1565c0")
FAN = ("#f3e5f5", "#6a1b9a")

def option_a(ox, oy):
    blocks = [
        (0.5, 1.8, 4.7, 5.9, "音频前端", "9 件 · 3×3 竖排", *AUDIO),
        (5.1, 1.8, 11.5, 6.4, "升压", "12 件 · 大件 + 小件成排", *BOOST),
        (3.9, 7.0, 7.7, 10.6, "U1 · C11 · R10", "CH32V003", *MCU),
        (0.6, 11.0, 5.0, 13.5, "风扇驱动", "5 件 · 成排", *FAN),
    ]
    return panel(ox, oy, "方案 A · 分区对齐", "四块对齐、竖排 3×3（上一版思路的整齐版）", PADS_TOP + PADS_BOT, blocks, [])

def option_b(ox, oy):
    # 主控居中：U1 居中，音频在左，升压在右，驱动在下
    blocks = [
        (0.5, 1.8, 4.4, 6.4, "音频前端", "9 件 · 3×3 竖排", *AUDIO),
        (5.2, 1.8, 11.5, 5.6, "升压", "12 件 · 大件 + 小件成排", *BOOST),
        (4.4, 6.6, 8.0, 10.2, "U1 · C11 · R10", "CH32V003", *MCU),
        (0.6, 11.0, 5.4, 13.5, "风扇驱动", "5 件 · 成排", *FAN),
    ]
    return panel(ox, oy, "方案 B · 主控居中", "U1 放中心，音频左 / 电源右 / 驱动下", PADS_TOP + PADS_BOT, blocks, [])

def option_c(ox, oy):
    blocks = [
        (0.5, 1.8, 6.0, 5.6, "音频前端", "9 件 · 3×3 竖排", *AUDIO),
        (6.4, 1.6, 11.5, 6.6, "升压", "12 件 · 大件 + 小件成排", *BOOST),
        (0.5, 6.2, 5.6, 10.4, "U1 · C11 · R10", "CH32V003", *MCU),
        (6.0, 7.0, 11.5, 10.4, "风扇驱动", "5 件 · 成排", *FAN),
    ]
    return panel(ox, oy, "方案 C · 左右分栏", "左：信号链（音频→主控）；右：电源/驱动", PADS_TOP + PADS_BOT, blocks, [])

def main():
    W, H = 3 * 480 + 20, 700
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
             f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
    parts.append(panel.__doc__ or "")
    for i, fn in enumerate((option_a, option_b, option_c)):
        parts.append(fn(20 + i * 480, 90))
    # legend
    parts.append('<text x="20" y="640" font-size="13" fill="#333">红圆 = 接口焊盘（⌀1mm）；框内字 = 功能块。色：绿=音频，橙=升压，蓝=主控，紫=风扇。网格 1mm。</text>')
    parts.append('<text x="20" y="662" font-size="13" fill="#333">三张图都只是「示意」：没有改 PCB / 原理图。</text>')
    parts.append("</svg>")
    svg = OUT / "layout-options.svg"
    svg.write_text("\n".join(parts), encoding="utf-8")
    png = OUT / "layout-options.png"
    url = "file:///" + str(svg).replace("\\", "/")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    f"--window-size={W},{H}", f"--screenshot={png}", url],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print(png, png.stat().st_size)

if __name__ == "__main__":
    main()
