"""S01 DI 输入前级：阈值与角点分析。

输出 work/sim/results/s01-report.md
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]        # circuit/
sys.path.insert(0, str(ROOT / "tools"))

from ngspice_runner import Ngspice                # noqa: E402

TEMPLATE = """* S01 DI front-end corner run
V1 in 0 0
R1 in a {r1}
R2 a 0 {r2}
D1 0 a DZ
R3 a out 1k
C1 out 0 100n
.model DZ D(IS=1e-14 N=1.5 BV={bv} IBV=5m RS=1)
.dc V1 0 30 0.1
.end
"""

VIH = 0.7 * 3.3          # STM32F103 VIH ≈ 0.7×VDD = 2.31 V


def crossing(pts: list[tuple[float, float]], level: float) -> float | None:
    """返回 v(out) 首次达到 level 时的 Vin（线性插值）。"""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if y0 < level <= y1:
            return x0 + (level - y0) * (x1 - x0) / (y1 - y0)
    return None


def at(pts: list[tuple[float, float]], x: float) -> float:
    best = min(pts, key=lambda p: abs(p[0] - x))
    return best[1]


def main() -> int:
    ng = Ngspice()
    rows = []

    cases = [
        ("标称", 22e3, 5.6e3, 3.3),
        ("R-1%", 21.78e3, 5.6e3, 3.3),
        ("R+1%", 22.22e3, 5.6e3, 3.3),
        ("R1+1% R2-1%", 22.22e3, 5.544e3, 3.3),
        ("R1-1% R2+1%", 21.78e3, 5.656e3, 3.3),
        ("Vz-5%", 22e3, 5.6e3, 3.135),
        ("Vz+5%", 22e3, 5.6e3, 3.465),
        ("最坏组合 R1+1% R2-1% Vz+5%", 22.22e3, 5.544e3, 3.465),
    ]

    for name, r1, r2, bv in cases:
        net = TEMPLATE.format(r1=f"{r1:.0f}", r2=f"{r2:.0f}", bv=f"{bv:.3f}")
        data = ng.run_netlist(net, ["v(out)"], tag="s01c")["v(out)"]
        rows.append(
            {
                "case": name,
                "vth": crossing(data, VIH),
                "v24": at(data, 24.0),
                "v30": at(data, 30.0),
            }
        )

    outdir = ROOT / "work" / "sim" / "results"
    outdir.mkdir(parents=True, exist_ok=True)
    md = ["# S01 DI 输入前级 · 仿真结论", "", f"判定阈值取 VIH = {VIH:.2f} V（0.7×3.3 V）", "",
          "| 工况 | 触发阈值 Vin (V) | 24 V 时引脚电压 (V) | 30 V 时引脚电压 (V) |", "|---|---|---|---|"]
    for r in rows:
        vth = f"{r['vth']:.2f}" if r["vth"] else "未触发"
        md.append(f"| {r['case']} | {vth} | {r['v24']:.3f} | {r['v30']:.3f} |")

    ths = [r["vth"] for r in rows if r["vth"]]
    vmax = max(r["v30"] for r in rows)
    md += [
        "",
        f"- 阈值范围：**{min(ths):.2f} – {max(ths):.2f} V**（设计目标 9–15 V）",
        f"- 30 V 输入时引脚最高电压：**{vmax:.3f} V**，{ '[OK] 低于 3.6 V 绝对最大值' if vmax < 3.6 else '[FAIL] 超过 3.6 V，必须调整' }",
        "",
    ]
    (outdir / "s01-report.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
