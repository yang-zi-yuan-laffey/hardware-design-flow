import pathlib, re
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\报名-项目目标简述.md")
s = p.read_text(encoding="utf-8")
start = s.index("1. 场景与痛点")
end = s.index("---", start)
body = s[start:end].strip()
print("简述字符数(含换行):", len(body))
print("去空白字符数:", len(re.sub(r"\s", "", body)))
