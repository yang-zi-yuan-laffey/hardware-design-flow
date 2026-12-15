import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\references\流程封装素材.md")
s = p.read_text(encoding="utf-8")
i = s.find("七点五")
print("--- 当前段落 ---")
print(s[i-10:i+260])
