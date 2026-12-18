import pathlib, shutil
root = pathlib.Path(r"D:\大肥鱼工作区\circuit")
rd = root / "references"
norm = rd / "规范"
norm.mkdir(exist_ok=True)

# ---- 作图规范 ----
s = (rd / "作图标准.md").read_text(encoding="utf-8")
s = s.replace("# 作图标准", "# 作图规范")
s = s.replace("- **测试输出顺序**：①电路图 → ②接线图 → ③元器件清单（位号/规格/数量）→ ④测试项\n", "")
s = s.replace("> 来自风扇板项目里用户逐条提出的要求。画图前先读这一页，画完按\"自检\"过一遍。",
              "> 来自用户逐条提出的作图要求。画图前先读这一页，画完按「自检」过一遍。\n> 测试内容的输出顺序（电路图 → 接线图 → 元器件清单 → 测试项）见 `测试规范.md`。")
(norm / "作图规范.md").write_text(s, encoding="utf-8")

# ---- 测试规范（测试项规范 + 测试输出格式）----
t = (rd / "测试项规范.md").read_text(encoding="utf-8")
head = """# 测试规范

> 测试的「输出格式」和「测试项制定」都在这一页。给用户测试内容前先读。

## 一、测试内容的输出顺序与格式（固定）

每次给测试内容，都按这个顺序、按这个格式给齐：

1. **电路图**（SVG → PNG）
2. **接线图**（面包板接线图，SVG → PNG）
3. **元器件清单**（位号 / 规格 / 数量；缺件写替代做法）
4. **测试项**（测什么 / 怎么测 / 期望 / 不合格怎么办；必须项标 ★）

- 电路图和接线图**必须一起给**，不能只给一张，也别让用户拼着看
- 图上要有位号、元件值、节点名、列号/行号、测量点与判据（作图要求见 `作图规范.md`）
- 每项要有判据；没有判据、只「记录一下」的项，除非是评估余量，否则删掉
- 每一步测试内容都按这个格式给，包括「重测」的项

"""
t = t.replace("# 测试项规范\n\n> 制定测试项时先过一遍这一页；不必要的不写，必须的标 ★。\n\n", "")
t = head + t
t = t.replace("[面包板测试计划.md](面包板测试计划.md)", "[面包板测试计划.md](../../fan-board/work/面包板测试计划.md)")
t = t.replace("## 一、制定测试项时的自我审查", "## 二、制定测试项时的自我审查")
t = t.replace("## 二、精度：够用就行", "## 三、精度：够用就行")
t = t.replace("## 三、清单格式", "## 四、清单格式")
t = t.replace("## 四、本次应用（面包板测试计划）", "## 五、本次应用（面包板测试计划）")
(norm / "测试规范.md").write_text(t, encoding="utf-8")

# 删除旧文件
for f in ("作图标准.md", "测试项规范.md"):
    p = rd / f
    if p.exists(): p.unlink()

# ---- SKILL.md 更新（仓库 + 已安装）----
for pth in [r"D:\大肥鱼工作区\circuit\SKILL.md",
            r"C:\Users\28065\.dsh\skills\hardware-design-flow\SKILL.md"]:
    p = pathlib.Path(pth); x = p.read_text(encoding="utf-8")
    x = x.replace("references/作图标准.md", "references/规范/作图规范.md")
    x = x.replace("references/测试项规范.md", "references/规范/测试规范.md")
    x = x.replace("## 作图约定（硬性）\n\n> 画图前先读 `references/规范/作图规范.md`；画完按里面的自检清单过一遍。",
                  "## 作图 / 测试约定（硬性）\n\n> 画图前读 `references/规范/作图规范.md`；给测试内容前读 `references/规范/测试规范.md`。")
    p.write_text(x, encoding="utf-8")

# ---- 计划里的引用 ----
p = root / "fan-board/work/面包板测试计划.md"
x = p.read_text(encoding="utf-8").replace("references/测试项规范.md", "references/规范/测试规范.md")
p.write_text(x, encoding="utf-8")

# ---- 已安装 skill：同步 references ----
inst = pathlib.Path(r"C:\Users\28065\.dsh\skills\hardware-design-flow\references")
(inst / "规范").mkdir(exist_ok=True)
for f in ("作图规范.md", "测试规范.md"):
    shutil.copyfile(norm / f, inst / "规范" / f)
for f in ("作图标准.md", "测试项规范.md"):
    q = inst / f
    if q.exists(): q.unlink()
print("done")
