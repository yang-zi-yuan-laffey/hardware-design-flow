import pathlib, shutil
shutil.copyfile(r"D:\大肥鱼工作区\circuit\references\测试项规范.md",
                r"C:\Users\28065\.dsh\skills\hardware-design-flow\references\测试项规范.md")
for pth in [r"D:\大肥鱼工作区\circuit\SKILL.md",
            r"C:\Users\28065\.dsh\skills\hardware-design-flow\SKILL.md"]:
    p = pathlib.Path(pth); s = p.read_text(encoding="utf-8")
    if "测试项规范.md" not in s:
        s = s.replace("| `references/作图标准.md` | **每次画图之前** |",
                      "| `references/作图标准.md` | **每次画图之前** |\n| `references/测试项规范.md` | **制定测试项/测试计划之前** |")
        p.write_text(s, encoding="utf-8")
        print("linked", pth)
