import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\references\作图标准.md")
s = p.read_text(encoding="utf-8")
if "不压线、不压标签" not in s:
    s = s.replace("若实际用无极性陶瓷电容，按图插即可——`+ / −` 只对电解/钽电容有方向意义",
                  "若实际用无极性陶瓷电容，按图插即可——`+ / −` 只对电解/钽电容有方向意义；符号放在元件两端附近，不压线、不压标签")
    p.write_text(s, encoding="utf-8")
    print("rule note added")
