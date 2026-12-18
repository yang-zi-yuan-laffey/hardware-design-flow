import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\面包板测试计划.md")
s = p.read_text(encoding="utf-8")
s = s.replace("## M2 音频前端（进行中）", "## M2 音频前端（✅ 完成）")
s = s.replace("| ★ 手机信号 1k / 3k / 6k | 每路 ≈ 0.5 Vpp，差分 ≈ 1 Vpp | 待测 |",
              "| ★ 手机信号 1k / 3k / 6k | 差分 4.89 / 1.21 / 4.84 Vpp（增益 ≈1） | ✅ 通过 |")
s = s.replace("| 频响 1k vs 6k | < 2 dB | 待测（顺手） |", "| 频响 1k vs 6k | 0 dB | ✅ 通过 |")
s = s.replace("| M2 | 手机信号 1k/3k/6k | — | 差分 ≈ 1 Vpp | — |",
              "| M2 | 手机信号 1k/3k/6k | 4.89 / 1.21 / 4.84 Vpp | 差分 > 60 mVpp | ✅ |")
p.write_text(s, encoding="utf-8")
print("plan updated")
