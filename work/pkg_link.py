import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\流程封装素材.md")
s = p.read_text(encoding="utf-8")
s = s.replace("## 八、维护方式",
"""## 七点五、素材包位置

已把素材收集到 `skill-封装/` 目录（`SKILL.md.draft` + references + templates + scripts）：
- 见 `skill-封装/README.md` 的目录说明
- 草稿**未安装**到 `~/.dsh/skills/`

## 八、维护方式""")
p.write_text(s, encoding="utf-8")
print("ok")
