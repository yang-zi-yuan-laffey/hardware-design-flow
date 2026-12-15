import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\测试记录-面包板.md")
s = p.read_text(encoding="utf-8")
s = s.replace("| 3 | 反接保护 | 待测 | — |",
              "| 3 | 反接保护 | V5 0.001 V、VIN 0.001 V、VBAT −3.7 V；电源表头显示 6 mA，悬空后仍显示 → 表头误差 | ✅ 通过 |")
p.write_text(s, encoding="utf-8")
print("测试记录已更新")

# 工具注意事项：记电源表头误差
for pth in [r"D:\大肥鱼工作区\circuit\references\工具注意事项.md",
            r"C:\Users\28065\.dsh\skills\hardware-design-flow\references\工具注意事项.md"]:
    q = pathlib.Path(pth); t = q.read_text(encoding="utf-8")
    if "表头误差" not in t:
        t = t.rstrip() + """

## 仪表

- **可调电源的小电流读数是表头误差**：反接/空载时悬空也显示 0.006 A。判断"到底有没有电流"时，先断线对比，或万用表串联复测
- 万用表测 V5 时，注意反接测试里地参考会变（GND 轨 = 电源 +），别把"OUT+ 对 GND 轨"当成 V5
"""
        q.write_text(t, encoding="utf-8")
        print("工具注意事项已加仪表注意:", pth)
