import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\state.yaml")
s = p.read_text(encoding="utf-8")
s = s.replace("  - C9 取 100nF（10µF 会抹平 PWM），PWM 兼容性待实测（见 SB-18）",
              "  - SB-18：C9=10µF 时 50% 占空比≈满速 → 低档能否成立待 MCU 阶段测 <50% 占空比；不行则退两档（改 FR-002）")
s = s.replace("  - D1=B5819W、C9=100nF、EP 接地（按独立审查修正）",
              "  - D1=B5819W、C9=10µF 电解（2026-12-19 面包板实测：100nF 50% 不转，10µF 能转）、EP 接地")
s = s.replace('    "3.5 面包板": in_progress # M1 电源通过（5/5）；待 M2 音频、M3 风扇、联合、SB-18 PWM',
              '    "3.5 面包板": done   # M1 5/5、M2 ★通过、M3 100% ✅；联合测试删除（转 PCB 后整机测）；SB-18 低档占空比转 MCU 阶段')
s = s.replace("next_action: 3.5 面包板 M1 已通过；下一步 M2 音频前端",
              "next_action: 3.5 面包板完成 → 下一步 4.1 布局规划（PCB）")
p.write_text(s, encoding="utf-8")
print("state updated")
