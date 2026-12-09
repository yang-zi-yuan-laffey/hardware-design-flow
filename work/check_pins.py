import re, pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\接口.md")
txt = p.read_text(encoding="utf-8")
sec = txt.split("## 1. 主控引脚分配")[1].split("## 2.")[0]
rows = [l for l in sec.splitlines() if l.startswith("|")]
rows = [r for r in rows if not re.match(r"^\|\s*-", r) and "脚号" not in r]
pins, names = [], []
for r in rows:
    c = [x.strip().strip("*") for x in r.strip("|").split("|")]
    if len(c) < 4: continue
    pins.append(c[0]); names.append(c[2])
print("引脚行数:", len(pins))
print("脚号连续 1-20:", pins == [str(i) for i in range(1,21)])
dup = [n for n in names if names.count(n) > 1 and n not in ("备用","GND","+5 V")]
print("功能名重复:", set(dup) if dup else "无")
fl = [n for n in names if n not in ("备用","GND","+5 V")]
print("已分配功能:", fl)
# 交叉核对 ADC 通道
exp = {"AUDIO_A":"ADC_IN2(PC4)","AUDIO_B":"ADC_IN4(PD3)","FAN_PWM":"TIM1_CH3(PC3)"}
print("ADC/PWM 核对:", all(k in fl for k in exp))
