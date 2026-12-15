"""仿真 CLI：执行一个 .cir，导出 CSV，打印摘要。

用法：
    python sim_cli.py <netlist.cir> <vector> [<vector> ...]

结果写入 work/sim/results/<netlist名>_<vector>.csv
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]           # circuit/
sys.path.insert(0, str(ROOT / "tools"))

from ngspice_runner import Ngspice                    # noqa: E402


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 2
    cir = Path(argv[1])
    vectors = argv[2:]
    if not cir.is_absolute():
        cir = ROOT / cir
    netlist = cir.read_text(encoding="utf-8", errors="replace")
    netlist = netlist.encode("ascii", "ignore").decode("ascii")

    ng = Ngspice()
    print(f"ngspice: {ng.version()}")
    data = ng.run_netlist(netlist, vectors, tag=cir.stem[:20])

    outdir = ROOT / "work" / "sim" / "results"
    outdir.mkdir(parents=True, exist_ok=True)

    for vec, pts in data.items():
        safe = re.sub(r"[^0-9A-Za-z_-]", "_", vec)
        csv_path = outdir / f"{cir.stem}_{safe}.csv"
        with csv_path.open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["x", vec])
            w.writerows(pts)
        if not pts:
            print(f"{vec}: 空")
            continue
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        print(f"{vec}: n={len(pts)}  x=[{min(xs):.4g}, {max(xs):.4g}]  y=[{min(ys):.4g}, {max(ys):.4g}]  last=({xs[-1]:.4g}, {ys[-1]:.4g})")
        print(f"   -> {csv_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
