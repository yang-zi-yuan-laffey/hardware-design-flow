import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
s = s.replace("| 5 | 纹波 | 示波器显示 1 kHz、约 4.6–5.2 Vpp（CH1 2V/div，500us / 200us）；非开关纹波，待确认测点/设置 | ⚠️ 待查 |",
"""| 5 | 纹波 | 示波器显示 1 kHz、约 4.6–5.2 Vpp（CH1 2V/div，500us / 200us）；非开关纹波，待确认测点/设置 | ⚠️ 待查 |
| 5a | 纹波（拔掉风扇，CH2 200mV/div、500ns/div） | **≈ 40 mVpp**（开关纹波） | ✅ 通过（< 100 mVpp） |
| 5b | 纹波（接风扇，CH1 200mV/div、200µs/div） | **≈ 0.42 Vpp**，约 1.5–2 kHz（风扇换相） | ⚠️ 待确认/需滤波 |""")
p.write_text(s, encoding="utf-8")
print("记录已更新")
