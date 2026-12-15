import pathlib, re
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\报名-项目目标简述.md")
s = p.read_text(encoding="utf-8")
s = s.replace("④ 立创 EDA CLI 驱动", "④ 嘉立创 EDA CLI 驱动")
s = s.replace("使用嘉立创 EDA 专业版内置 CLI", "使用嘉立创 EDA 专业版内置 CLI")
s = s.replace("交付：GitHub 开源仓库（SKILL.md、references、templates、scripts）、中文 README 与目标验收表、不少于 3 个可运行案例（案例 1：手机风扇调试板完整流程，含需求/接口/原理图/ERC/仿真/面包板）。每个案例给出输入、运行命令、预期结果与实测输出。",
              "交付形态：可安装的 Agent Skill（一行命令装入 DSH / Codex / Claude Code 等宿主）+ 一组可运行脚本；配 GitHub 开源仓库（SKILL.md、references、templates、scripts）、中文 README 与目标验收表、不少于 3 个可运行案例（案例 1：手机风扇调试板完整流程，含需求/接口/原理图/ERC/仿真/面包板/PCB/打样）。每个案例给出输入、运行命令、预期结果与实测输出。")
p.write_text(s, encoding="utf-8")
body = s[s.index("1. 场景与痛点"):].strip()
print("字符数(含换行):", len(body))
print("去空白字符数:", len(re.sub(r"\s", "", body)))
