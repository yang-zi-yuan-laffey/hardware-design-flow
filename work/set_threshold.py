import pathlib
root = pathlib.Path(r"D:\大肥鱼工作区\circuit")
base = root/"fan-board"

# 1) 接口：门限 100 -> 60 mV
p = base/"接口.md"; s = p.read_text(encoding="utf-8")
s = s.replace("- 版本：v1.5（2026-12-12：修正 ADC 表述、补连接器与 D1/C9 变更）",
              "- 版本：v1.6（2026-12-13：仿真后门限由 100 mV 降至 60 mV）")
s = s.replace("| 幅度门限 | 差分 ≥**100 mV**（约 20 码）才参与识别 |",
              "| 幅度门限 | 差分 ≥**60 mV**（约 12 码）才参与识别（仿真后下调：满音量 6 kHz 仅 191 mVpp，五成音量即 96 mVpp） |")
p.write_text(s, encoding="utf-8")

# 2) 软件在环模型：0.02 -> 0.012
p = base/"work/sim/detector.py"; s = p.read_text(encoding="utf-8")
s = s.replace("    amp_threshold: float = 0.02   # 归一化幅度门限",
              "    amp_threshold: float = 0.012  # 归一化幅度门限（=60 mV 差分，满量程 5 V）")
p.write_text(s, encoding="utf-8")

# 3) 听筒测试记录里的旧建议
p = base/"work/测试记录-听筒.md"; s = p.read_text(encoding="utf-8")
s = s.replace("5. **底噪低** —— 分档阈值可设在 100 mV / 300 mV，安全。",
              "5. **底噪低** —— 分档阈值可设在 60 mV / 300 mV，安全（60 mV 由 3.4 仿真后下调）")
p.write_text(s, encoding="utf-8")

# 4) 台账：记决定
p = base.parent/"台账.md"; s = p.read_text(encoding="utf-8")
row = "| D-08 | 2026-12-13 | 识别门限由 100 mV 降到 60 mV | 3.4 仿真：满音量 6 kHz 差分仅 191 mVpp（39 码），五成音量即 96 mVpp，原门限过于激进 |\n"
if "D-08" not in s:
    s = s.replace("## 变更", row + "\n## 变更", 1) if "## 变更" in s else s + "\n" + row
p.write_text(s, encoding="utf-8")

# 5) state：3.4 done
p = base/"state.yaml"; s = p.read_text(encoding="utf-8")
s = s.replace('    "3.4 仿真": todo          # 音频前端 + 升压外围',
              '    "3.4 仿真": done          # 音频前端：中点2.5V、带内0.76dB、6kHz差分191mVpp')
p.write_text(s, encoding="utf-8")
print("门限与文档已更新")
