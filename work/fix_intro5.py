import pathlib, re
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\报名-项目目标简述.md")
s = p.read_text(encoding="utf-8")
a = "交付形态：可安装的 Agent Skill（一行命令装入 DSH / Codex / Claude Code 等宿主）+ 一组可运行脚本；"
b = "交付形态：可安装的 Agent Skill（附安装脚本，可装入 DSH 等支持 Skill 的 Agent 宿主）+ 一组可运行脚本；"
assert a in s
s = s.replace(a, b)
c = "每个备选方案记录在\"搁置方案\"库（含恢复条件）"
d = "备选方案记录在\"搁置方案\"库（含恢复条件）"
assert c in s
s = s.replace(c, d)
p.write_text(s, encoding="utf-8")
body = s[s.index("1. 场景与痛点"):].strip()
print("字符数(含换行):", len(body))
print("去空白字符数:", len(re.sub(r"\s", "", body)))
print("模型数:", sum(1 for _ in []))
