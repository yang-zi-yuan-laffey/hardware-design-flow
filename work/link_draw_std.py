import pathlib, shutil
# 装到已安装 skill 的 references
shutil.copyfile(r"D:\大肥鱼工作区\circuit\references\作图标准.md",
                r"C:\Users\28065\.dsh\skills\hardware-design-flow\references\作图标准.md")
for pth in [r"D:\大肥鱼工作区\circuit\SKILL.md",
            r"C:\Users\28065\.dsh\skills\hardware-design-flow\SKILL.md"]:
    p = pathlib.Path(pth); s = p.read_text(encoding="utf-8")
    if "作图标准.md" not in s:
        s = s.replace("## 作图约定（硬性）",
                      "## 作图约定（硬性）\n\n> 画图前先读 `references/作图标准.md`；画完按里面的自检清单过一遍。")
        s = s.replace("| `references/工具注意事项.md` | 用 ngspice / 立创EDA 之前 |",
                      "| `references/工具注意事项.md` | 用 ngspice / 立创EDA 之前 |\n| `references/作图标准.md` | **每次画图之前** |")
        p.write_text(s, encoding="utf-8")
        print("updated", pth)
