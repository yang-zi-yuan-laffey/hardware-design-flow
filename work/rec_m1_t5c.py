import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
s = s.replace("| 5b | 纹波（接风扇，CH1 200mV/div、200µs/div） | **≈ 0.42 Vpp**，约 1.5–2 kHz（风扇换相） | ⚠️ 待确认/需滤波 |",
"""| 5b | 纹波（接风扇，CH1 200mV/div、200µs/div） | **≈ 0.42 Vpp**，约 1.5–2 kHz（风扇换相） | ⚠️ 待确认/需滤波 |
| 5c | 纹波（探头移到模块输出端，500ns/div，200mV/div） | 空载 ≈10–20 mVpp；风扇 ≈20–30 mVpp；47Ω ≈20–30 mVpp | ✅ 通过（< 100 mVpp）；之前的 0.42Vpp 疑为长地线拾取 |""")
p.write_text(s, encoding="utf-8")
print("记录已更新")
