import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
if "5d" not in s:
    s = s.replace("| 5c |", "| 5d | 纹波（带风扇，200µs/div，探头在模块输出端） | **≈ 45–60 mVpp**（1.5–2 kHz） | ✅ 通过（< 100 mVpp） |\n| 5c |")
p.write_text(s, encoding="utf-8")
print("record updated")
s2 = p.read_text(encoding="utf-8")
s2 = s2.replace("## M1 电源模块", "## M1 电源模块（✅ 5/5 通过）")
p.write_text(s2, encoding="utf-8")

st = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\state.yaml")
t = st.read_text(encoding="utf-8")
t = t.replace("stage: 2                 #", "stage: 3                 #")
t = t.replace('    "3.5 面包板": todo        # 用户搭建，含 SB-18 PWM 兼容实测',
              '    "3.5 面包板": in_progress # M1 电源通过（5/5）；待 M2 音频、M3 风扇、联合、SB-18 PWM')
t = t.replace("next_action: 原理图 v2.1 电气已定稿；待决：连接器尺寸（SB-19）、PWM 兼容性（SB-18）-> PCB 设计",
              "next_action: 3.5 面包板 M1 已通过；下一步 M2 音频前端")
st.write_text(t, encoding="utf-8")
print("state updated")
