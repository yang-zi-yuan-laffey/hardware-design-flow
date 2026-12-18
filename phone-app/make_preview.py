"""生成 APK 界面预览图（按 MainActivity 的实际布局画）。"""
from pathlib import Path

OUT = Path(__file__).resolve().parent
W, H = 540, 1170
FONT = "Microsoft YaHei, PingFang SC, Arial, sans-serif"

parts = []
def t(x, y, s, size=16, fill="#1A1A1A", anchor="middle", weight="normal"):
    parts.append(
        f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
        f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
def r(x, y, w, h, fill="#fff", stroke="#D0D5DD", rx=12, sw=1.5):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

parts.append(f'<rect width="{W}" height="{H}" fill="#F4F6FA"/>')
# 状态栏
t(24, 34, "21:08", 13, "#1A1A1A", "start", "600")
t(516, 34, "5G  ▮▮▮", 13, "#1A1A1A", "end")

# 标题区（dp(22) 边距 → 33px）
t(270, 108, "风扇音频命令", 30, "#1A1A1A", weight="700")
t(270, 146, "听筒输出 · 1k STOP / 2k LOW / 3k HIGH", 12, "#667085")
t(270, 164, "4k TIMER30 / 5k RESET / 6k HEARTBEAT", 12, "#667085")
t(270, 214, "未播放", 18, "#667085")

# 6 个按钮：3 行 × 2 列
names = ["1 kHz · STOP", "2 kHz · LOW", "3 kHz · HIGH", "4 kHz · TIMER30", "5 kHz · RESET", "6 kHz · HEARTBEAT"]
x0, bw, gap, bh = 33, 225, 24, 96
y0, vgap = 240, 12
for row in range(3):
    for c in range(2):
        i = row * 2 + c
        bx = x0 + c * (bw + gap)
        by = y0 + row * (bh + vgap)
        r(bx, by, bw, bh)
        t(bx + bw / 2, by + bh / 2 + 7, names[i], 19, "#1A1A1A")

# 停止按钮
sy = 240 + 3 * (96 + 12) + 28
r(33, sy, 474, 84, "#C0392B", "#C0392B", 12)
t(270, sy + 51, "停止", 22, "#FFFFFF", weight="600")

# 音量
vy = sy + 84 + 44
t(37, vy, "音量 100%", 15, "#344054", "start", "600")
parts.append(f'<rect x="37" y="{vy+22}" width="466" height="4" rx="2" fill="#D0D5DD"/>')
parts.append(f'<circle cx="503" cy="{vy+24}" r="13" fill="#C0392B"/>')

# 提示
ny = vy + 74
t(37, ny, "提示：声音走通信模式（听筒）。若听到的是扬声器，", 12, "#98A2B3", "start")
t(37, ny + 20, "请把手机音量键调到最大，或检查系统是否接管了通话路由。", 12, "#98A2B3", "start")

# 底部导航条
parts.append(f'<rect x="190" y="{H-22}" width="160" height="6" rx="3" fill="#CBD5E1"/>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       + "".join(parts) + "</svg>")
(OUT / "preview.svg").write_text(svg, encoding="utf-8")
print(OUT / "preview.svg")
