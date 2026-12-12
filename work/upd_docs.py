import pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board")

# 1. 需求：风扇第2脚
p = base/"需求.md"; s = p.read_text(encoding="utf-8")
s = s.replace("| 对外接口 | 听筒触点 ×2、电池座 ×2、风扇 ×3（V+/GND/TACH） |",
              "| 对外接口 | 听筒触点 ×2、电池座 ×2、风扇 ×3（**FAN_5V / FAN_RET / TACH**，FAN_RET 接 Q2 漏极、非公共地）、调试口 ×5 |")
p.write_text(s, encoding="utf-8")

# 2. 接口：单 ADC 表述
p = base/"接口.md"; s = p.read_text(encoding="utf-8")
s = s.replace("- 版本：v1.4（2026-12-10：ADC 门限定 100 mV；补升压肖特基说明）",
              "- 版本：v1.5（2026-12-12：修正 ADC 表述、补连接器与 D1/C9 变更）")
s = s.replace("| 前端增益 | **×1**（双 ADC 直采，无运放） | 设计 |",
              "| 前端采样 | **单 ADC 双通道顺序采样**（CH32V003 只有 1 组 ADC），无运放，增益 ×1 | 设计 |")
p.write_text(s, encoding="utf-8")

# 3. 错题本
p = base.parent/"错题本.md"; s = p.read_text(encoding="utf-8")
s += """
## E-011 · 同一个器件漏接两次

- **错在哪**：C11（主控去耦）在两次生成网表映射时都被漏掉，导致两端悬空
- **为什么犯**：网表映射是手写的字典，漏了一个键不会有任何报错；而"检查"只看网络数量是否对，没做"每个器件的每个引脚都必须有归属"的完备性校验
- **怎么防**：生成脚本必须做双向检查——①每个引脚要么映射到网络、要么在"允许悬空"白名单里；②每个网络至少两个连接点。缺一项就报错，不许静默通过
"""
p.write_text(s, encoding="utf-8")
print("docs updated")
