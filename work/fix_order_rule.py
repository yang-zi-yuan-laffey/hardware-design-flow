import pathlib
for pth in [r"D:\大肥鱼工作区\circuit\SKILL.md",
            r"C:\Users\28065\.dsh\skills\hardware-design-flow\SKILL.md"]:
    p = pathlib.Path(pth); s = p.read_text(encoding="utf-8")
    old = "- **涉及测试时，按顺序给齐：①元器件清单（位号/规格/数量）→ ②电路图 → ③接线图 → ④测试项**；不要只给其中一张，也别让用户拼着看"
    new = "- **涉及测试时，按顺序给齐：①电路图 → ②接线图 → ③元器件清单（位号/规格/数量）→ ④测试项**；不要只给其中一张，也别让用户拼着看"
    if old in s:
        s = s.replace(old, new)
        p.write_text(s, encoding="utf-8")
        print("规则顺序已改:", pth)
