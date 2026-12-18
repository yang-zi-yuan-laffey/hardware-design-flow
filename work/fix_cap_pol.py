import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\scripts\bench_a_svg.py")
s = p.read_text(encoding="utf-8")
# C7：左=第9列 AUD_A(+)，右=第11列 GND(-)
s = s.replace('    s.text(475, 285, "+", size=13, fill=INK, weight="700")\n    s.text(415, 285, "−", size=13, fill=INK, weight="700")',
              '    s.text(415, 285, "+", size=13, fill=INK, weight="700")\n    s.text(475, 285, "−", size=13, fill=INK, weight="700")')
# C8：左=第16列 AUD_B(+)，右=第18列 GND(-)
s = s.replace('    s.text(835, 285, "+", size=13, fill=INK, weight="700")\n    s.text(775, 285, "−", size=13, fill=INK, weight="700")',
              '    s.text(775, 285, "+", size=13, fill=INK, weight="700")\n    s.text(835, 285, "−", size=13, fill=INK, weight="700")')
p.write_text(s, encoding="utf-8")

# 规则措辞与图上一致
q = pathlib.Path(r"D:\大肥鱼工作区\circuit\references\作图标准.md")
t = q.read_text(encoding="utf-8")
t = t.replace("- **电容要标正负极**：图上的每个电容都要有极性标识——有极性电容（电解/钽）标 `+` / `−`（电路图：电位高的一端为 `+`；接线图：标在正极脚上）；无极性陶瓷电容标「无极性」",
              "- **电容要标正负极**：图上的每个电容都要标 `+` / `−`（`+` = 电位高的一端，电路图/接线图一致）；若实际用无极性陶瓷电容，按图插即可——`+ / −` 只对电解/钽电容有方向意义")
t = t.replace("- [ ] 电容标了极性（+ / − 或「无极性」）", "- [ ] 电容标了极性（+ / −，且方向对）")
q.write_text(t, encoding="utf-8")
for pth in [r"D:\大肥鱼工作区\circuit\SKILL.md",
            r"C:\Users\28065\.dsh\skills\hardware-design-flow\SKILL.md"]:
    pp = pathlib.Path(pth); ss = pp.read_text(encoding="utf-8")
    ss = ss.replace("- **电容要标正负极**：极性电容标 `+` / `−`（高电位端为 `+`）；陶瓷无极性标「无极性」",
                    "- **电容要标正负极**：每个电容标 `+` / `−`（高电位端为 `+`）；无极性陶瓷电容照图插即可")
    pp.write_text(ss, encoding="utf-8")
print("fixed C7/C8 polarity + wording")
