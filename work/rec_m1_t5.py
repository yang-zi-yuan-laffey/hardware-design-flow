import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
s = s.replace("| 5 | 纹波 | 待测 | — |",
              "| 5 | 纹波 | 示波器显示 1 kHz、约 4.6–5.2 Vpp（CH1 2V/div，500us / 200us）；非开关纹波，待确认测点/设置 | ⚠️ 待查 |")
p.write_text(s, encoding="utf-8")
print("ok")
