"""用 PIL 把 3.4 仿真结果画成 PNG（不依赖 matplotlib）。"""
import csv
import math
import pathlib

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
RES = ROOT / "work" / "sim" / "results"
OUT = ROOT / "fan-board" / "work" / "sim" / "figs"
OUT.mkdir(parents=True, exist_ok=True)

FONT = "C:/Windows/Fonts/msyh.ttc"
W, H = 1400, 760
BG, FG, GRID = (255, 255, 255), (30, 30, 30), (225, 225, 225)


def font(size):
    try:
        return ImageFont.truetype(FONT, size)
    except Exception:
        return ImageFont.load_default()


def load(name, col=1):
    with open(RES / name, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    out = []
    for r in rows[1:]:
        try:
            out.append((float(r[0]), float(r[col])))
        except Exception:
            continue
    return out


class Plot:
    def __init__(self, w, h, title, xlabel, ylabel):
        self.img = Image.new("RGB", (w, h), BG)
        self.d = ImageDraw.Draw(self.img)
        self.l, self.r, self.t, self.b = 110, w - 40, 70, h - 70
        self.f_title, self.f_lab, self.f_tick = font(26), font(17), font(14)
        self.d.text((w // 2, 30), title, fill=FG, font=self.f_title, anchor="mm")
        self.d.text(((self.l + self.r) // 2, h - 26), xlabel, fill=FG, font=self.f_lab, anchor="mm")
        self.title_y = ylabel
        self.img_rot = None

    def axes(self, xmin, xmax, ymin, ymax, ylabel=None, xticks=None, yticks=None, logx=False):
        d, l, r, t, b = self.d, self.l, self.r, self.t, self.b
        d.rectangle([l, t, r, b], outline=FG, width=2)
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        self.logx = logx
        for yv in (yticks or []):
            y = self.y(yv)
            d.line([l, y, r, y], fill=GRID, width=1)
            d.text((l - 10, y), f"{yv:g}", fill=FG, font=self.f_tick, anchor="rm")
        for xv in (xticks or []):
            x = self.x(xv)
            d.line([x, t, x, b], fill=GRID, width=1)
            lab = f"{xv:g}" if xv < 1000 else f"{xv/1000:g}k"
            d.text((x, b + 8), lab, fill=FG, font=self.f_tick, anchor="mt")
        if ylabel:
            self.d.text((12, (self.t + self.b) // 2), ylabel,
                        fill=FG, font=self.f_lab, anchor="lm")

    def x(self, v):
        if self.logx:
            return self.l + (math.log10(v) - math.log10(self.xmin)) / (math.log10(self.xmax) - math.log10(self.xmin)) * (self.r - self.l)
        return self.l + (v - self.xmin) / (self.xmax - self.xmin) * (self.r - self.l)

    def y(self, v):
        return self.b - (v - self.ymin) / (self.ymax - self.ymin) * (self.b - self.t)

    def hline(self, v, color, dash=False, width=2):
        y = self.y(v)
        if dash:
            x = self.l
            while x < self.r:
                self.d.line([x, y, min(x + 9, self.r), y], fill=color, width=width)
                x += 18
        else:
            self.d.line([self.l, y, self.r, y], fill=color, width=width)

    def polyline(self, pts, color, width=3):
        xy = [(self.x(a), self.y(bb)) for a, bb in pts
              if self.xmin <= a <= self.xmax and self.ymin <= bb <= self.ymax]
        if len(xy) > 1:
            self.d.line(xy, fill=color, width=width, joint="curve")

    def dot(self, xv, yv, color, r=7):
        x, y = self.x(xv), self.y(yv)
        self.d.ellipse([x - r, y - r, x + r, y + r], fill=color)

    def text(self, x, y, s, color, size=15, anchor="lm"):
        self.d.text((x, y), s, fill=color, font=font(size), anchor=anchor)

    def save(self, name):
        p = OUT / name
        self.img.save(p)
        return p


BLUE, RED, GREEN, ORANGE, PURPLE = (31, 119, 180), (214, 39, 40), (44, 160, 44), (255, 127, 14), (148, 103, 189)
CMDS = [(1000, "STOP"), (2000, "LOW"), (3000, "HIGH"), (4000, "TIMER30"), (5000, "RESET"), (6000, "HEARTBEAT")]


def fig_ac():
    data = [(f, g) for f, g in load("s31-audio-ac_vm_aud_a_.csv") if f > 0]
    p = Plot(W, H, "图 1  音频前端幅频特性（源阻抗 40 kΩ，偏置电阻 10 kΩ）",
             "频率 (Hz，对数)", "增益 V(aud_a)/V(src)")
    p.axes(100, 100000, 0, 0.32, "增益", xticks=[100, 1000, 10000, 100000],
           yticks=[0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3], logx=True)
    # 1–6 kHz 频带
    x1, x2 = p.x(1000), p.x(6000)
    band = Image.new("RGB", (int(x2 - x1), p.b - p.t), (255, 235, 160))
    p.img.paste(band, (int(x1), p.t))
    p.d.rectangle([p.l, p.t, p.r, p.b], outline=FG, width=2)
    p.polyline(data, BLUE, 4)
    for f, name in CMDS:
        g = min(data, key=lambda t: abs(t[0] - f))[1]
        p.dot(f, g, RED)
        p.text(p.x(f), p.y(g) - 16, f"{g:.3f}", RED, 13, "mb")
    p.text(W // 2, 90,
           "1k STOP   2k LOW   3k HIGH   4k TIMER30   5k RESET   6k HEARTBEAT",
           RED, 16, "mm")
    p.text(p.l + 14, p.t + 18, "黄色带 = 1–6 kHz 命令频段", (140, 110, 0), 15)
    p.text(p.l + 14, p.t + 42, "全带增益 0.19–0.21，起伏仅 0.76 dB", (140, 110, 0), 15)
    return p.save("fig1-ac.png")


def fig_tran():
    a = load("s32-audio-tran_v_aud_a_.csv")
    b = load("s32-audio-tran_v_aud_b_.csv")
    n = min(len(a), len(b))
    t = [a[i][0] * 1000 for i in range(n)]
    va = [a[i][1] for i in range(n)]
    vb = [b[i][1] for i in range(n)]
    dv = [(va[i] - vb[i]) * 1000 for i in range(n)]

    p = Plot(W, H, "图 2  6 kHz 双通道瞬态与差分量（每端 ±0.25 V 反相）", "时间 (ms)", "电压 (V)")
    p.l, p.b = 110, 420
    p.axes(0, 2, 2.40, 2.60, "电压 (V)", xticks=[0, 0.5, 1, 1.5, 2],
           yticks=[2.40, 2.45, 2.50, 2.55, 2.60])
    p.polyline(list(zip(t, va)), BLUE, 2)
    p.polyline(list(zip(t, vb)), ORANGE, 2)
    p.hline(2.5, (120, 120, 120), dash=True, width=1)
    p.text(p.x(0.05), p.y(2.52), "AUD_A", BLUE, 15)
    p.text(p.x(0.05), p.y(2.48), "AUD_B", ORANGE, 15)
    p.text(p.x(1.55), p.y(2.535), "中点 2.500 V", (110, 110, 110), 14)

    q = Plot(W, H, "", "时间 (ms)", "差分 (mV)")
    q.img = p.img
    q.d = p.d
    q.l, q.r, q.t, q.b = 110, W - 40, 470, 700
    q.axes(0, 2, -120, 120, "差分 (mV)", xticks=[0, 0.5, 1, 1.5, 2],
           yticks=[-100, -60, 0, 60, 100])
    q.polyline(list(zip(t, dv)), GREEN, 2)
    q.hline(100, RED, dash=True, width=1)
    q.hline(-100, RED, dash=True, width=1)
    q.hline(60, PURPLE, dash=True, width=1)
    q.hline(-60, PURPLE, dash=True, width=1)
    q.text(q.x(0.05), q.y(108), "±100 mV 旧门限", RED, 13)
    q.text(q.x(0.05), q.y(72), "±60 mV 新门限", PURPLE, 13)
    q.text(q.x(1.62), q.y(77), "实测差分幅度 95.7 mV", GREEN, 14)
    return p.save("fig2-tran.png")


def fig_threshold():
    th = [0.004, 0.006, 0.008, 0.010, 0.012]
    cmd = [18, 18, 18, 18, 18]
    music = [26, 3, 2, 1, 0]
    p = Plot(W, H - 60, "图 3  门限扫描：灵敏度和抗误触发是一对矛盾",
             "归一化幅度门限（0.006 = 60 mV 差分峰峰）", "连续窗口数")
    p.axes(0, 5, 0, 30, "连续窗口数", yticks=[0, 6, 12, 18, 24, 30])
    p.d.text((p.x(0.5), p.b + 8), "", fill=FG)
    labels = ["0.004", "0.006", "0.008", "0.010", "0.012"]
    for i, lab in enumerate(labels):
        cx = p.x(i + 0.5)
        p.d.text((cx, p.b + 8), lab, fill=FG, font=p.f_tick, anchor="mt")
        # 命令柱
        p.d.rectangle([cx - 40, p.y(cmd[i]), cx - 6, p.b], fill=BLUE)
        p.d.text((cx - 23, p.y(cmd[i]) - 12), str(cmd[i]), fill=BLUE, font=p.f_tick, anchor="mb")
        # 音乐柱
        col = RED if music[i] >= 12 else ORANGE
        p.d.rectangle([cx + 6, p.y(music[i]), cx + 40, p.b], fill=col)
        p.d.text((cx + 23, p.y(music[i]) - 12), str(music[i]), fill=col, font=p.f_tick, anchor="mb")
    p.hline(12, RED, dash=True, width=2)
    p.hline(6, PURPLE, dash=True, width=2)
    p.text(p.r - 10, p.y(12) - 12, "命令需 12 窗口", RED, 14, "rt")
    p.text(p.r - 10, p.y(6) - 12, "心跳需 6 窗口", PURPLE, 14, "rt")
    # 选定区
    x1, x2 = p.x(0.5), p.x(1.5)
    p.d.rectangle([x1, p.t, x2, p.b], outline=(46, 125, 50), width=3)
    p.text((x1 + x2) / 2, p.t + 16, "→ 选定 0.006", (46, 125, 50), 16, "mt")
    p.text(p.l + 14, p.b - 18, "蓝=命令信号最长连击    橙/红=音乐最坏连击（≥12 会误触发）", (90, 90, 90), 14)
    return p.save("fig3-threshold.png")


if __name__ == "__main__":
    for p in (fig_ac(), fig_tran(), fig_threshold()):
        print(p)
