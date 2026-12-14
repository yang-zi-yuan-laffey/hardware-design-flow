"""把 3.4 仿真的结果画成图，便于人工核对。"""
import csv
import math
import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import rcParams

rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
rcParams["axes.unicode_minus"] = False

ROOT = pathlib.Path(__file__).resolve().parents[1]          # circuit/
RES = ROOT / "work" / "sim" / "results"
OUT = ROOT / "fan-board" / "work" / "sim" / "figs"
OUT.mkdir(parents=True, exist_ok=True)

CMDS = {1000: "STOP", 2000: "LOW", 3000: "HIGH",
        4000: "TIMER30", 5000: "RESET", 6000: "HEARTBEAT"}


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


def fig_ac():
    data = [(f, g) for f, g in load("s31-audio-ac_vm_aud_a_.csv") if f > 0]
    fs = [d[0] for d in data]
    gs = [d[1] for d in data]

    fig, ax = plt.subplots(figsize=(11, 5.2))
    ax.semilogx(fs, gs, lw=2, color="#1f77b4", label="AUD_A 增益")
    ax.axvspan(1000, 6000, color="#ffd966", alpha=0.25, label="1–6 kHz 命令带")
    for f, name in CMDS.items():
        g = min(data, key=lambda t: abs(t[0] - f))[1]
        ax.plot([f], [g], "o", ms=6, color="#d62728")
        ax.annotate(f"{name}\n{f/1000:g}k  {g:.3f}",
                    (f, g), textcoords="offset points", xytext=(0, -34),
                    ha="center", fontsize=8, color="#d62728")
    ax.set_xlabel("频率 (Hz)")
    ax.set_ylabel("增益  V(aud_a)/V(src)")
    ax.set_title("音频前端幅频特性（源阻抗 40 kΩ，偏置 10 kΩ）")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(loc="upper right")
    ax.set_ylim(0, 0.32)
    fig.tight_layout()
    p = OUT / "fig1-ac.png"
    fig.savefig(p, dpi=130)
    plt.close(fig)
    return p


def fig_tran():
    a = load("s32-audio-tran_v_aud_a_.csv")
    b = load("s32-audio-tran_v_aud_b_.csv")
    n = min(len(a), len(b))
    t = [a[i][0] * 1000 for i in range(n)]          # ms
    va = [a[i][1] for i in range(n)]
    vb = [b[i][1] for i in range(n)]
    d = [va[i] - vb[i] for i in range(n)]

    fig, axes = plt.subplots(2, 1, figsize=(11, 7), sharex=True)
    ax = axes[0]
    ax.plot(t, va, lw=1.6, label="AUD_A")
    ax.plot(t, vb, lw=1.6, label="AUD_B")
    ax.axhline(2.5, color="gray", ls="--", lw=1, label="中点 2.5 V")
    ax.set_ylabel("电压 (V)")
    ax.set_title("6 kHz 双通道瞬态（每端 ±0.25 V 反相输入）")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper right", ncol=3)

    ax = axes[1]
    ax.plot(t, [x * 1000 for x in d], lw=1.6, color="#2ca02c", label="差分 AUD_A − AUD_B")
    ax.axhline(0.100, color="#d62728", ls=":", lw=1.2, label="门限 +100 mV（旧）")
    ax.axhline(-0.100, color="#d62728", ls=":", lw=1.2)
    ax.axhline(0.060, color="#ff7f0e", ls="--", lw=1.2, label="门限 +60 mV（新）")
    ax.axhline(-0.060, color="#ff7f0e", ls="--", lw=1.2)
    ax.set_xlabel("时间 (ms)")
    ax.set_ylabel("差分 (mV)")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper right", ncol=3, fontsize=9)
    ax.set_xlim(0, 2)
    fig.tight_layout()
    p = OUT / "fig2-tran.png"
    fig.savefig(p, dpi=130)
    plt.close(fig)
    return p


def fig_threshold():
    """门限扫描：命令连击 vs 音乐连击（数据来自 sweep 实测）"""
    th = [0.004, 0.006, 0.008, 0.010, 0.012]
    cmd = [18, 18, 18, 18, 18]
    music = [26, 3, 2, 1, 0]
    need_cmd, need_hb = 12, 6

    fig, ax = plt.subplots(figsize=(9, 4.6))
    x = range(len(th))
    ax.bar([i - 0.2 for i in x], cmd, width=0.4, label="命令最长连击窗口", color="#1f77b4")
    ax.bar([i + 0.2 for i in x], music, width=0.4, label="音乐最长连击（12 种子最坏）", color="#ff7f0e")
    ax.axhline(need_cmd, color="#d62728", ls="--", lw=1.2, label=f"命令需要 {need_cmd} 窗口")
    ax.axhline(need_hb, color="#9467bd", ls=":", lw=1.2, label=f"心跳需要 {need_hb} 窗口")
    ax.set_xticks(list(x))
    ax.set_xticklabels([f"{v}" for v in th])
    ax.set_xlabel("归一化幅度门限（0.006 = 60 mV 差分峰峰）")
    ax.set_ylabel("连续窗口数")
    ax.set_title("门限扫描：灵敏度与抗误触发是矛盾的")
    ax.legend(fontsize=9)
    ax.grid(axis="y", alpha=0.3)
    ax.axvspan(0.6, 1.4, color="#c6efce", alpha=0.4)
    ax.annotate("选定 0.006", (1, 20), ha="center", fontsize=10, color="#2e7d32")
    fig.tight_layout()
    p = OUT / "fig3-threshold.png"
    fig.savefig(p, dpi=130)
    plt.close(fig)
    return p


if __name__ == "__main__":
    for p in (fig_ac(), fig_tran(), fig_threshold()):
        print(p)
