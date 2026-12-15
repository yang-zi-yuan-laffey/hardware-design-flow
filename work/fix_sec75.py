import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\references\流程封装素材.md")
s = p.read_text(encoding="utf-8")
old = """已把素材收集到 `skill-封装/` 目录（`SKILL.md.draft` + references + templates + scripts）：
- 见 `skill-封装/README.md` 的目录说明
- 草稿**未安装**到 `~/.dsh/skills/`"""
new = """已整理到仓库根：`SKILL.md` + `references/` + `templates/` + `scripts/`；
已安装到 `~/.dsh/skills/hardware-design-flow/`。"""
if old in s:
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print("已替换")
else:
    print("未找到，内容可能不同")
    i = s.find("七点五")
    print(repr(s[i:i+200]))
