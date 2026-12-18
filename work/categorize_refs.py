import pathlib, shutil
root = pathlib.Path(r"D:\大肥鱼工作区\circuit\references")
for d in ("防错", "流程"):
    (root / d).mkdir(exist_ok=True)
moves = {
    "错题本.md": "防错", "工具注意事项.md": "防错", "审图清单.md": "防错",
    "流程.md": "流程", "流程-详细版.md": "流程", "流程封装素材.md": "流程",
}
for name, d in moves.items():
    src = root / name
    dst = root / d / name
    if src.exists():
        shutil.move(str(src), str(dst))

# SKILL.md 路径更新（仓库 + 已安装）
for pth in [r"D:\大肥鱼工作区\circuit\SKILL.md",
            r"C:\Users\28065\.dsh\skills\hardware-design-flow\SKILL.md"]:
    p = pathlib.Path(pth); s = p.read_text(encoding="utf-8")
    s = s.replace("references/流程-详细版.md", "references/流程/流程-详细版.md")
    s = s.replace("references/审图清单.md", "references/防错/审图清单.md")
    s = s.replace("references/工具注意事项.md", "references/防错/工具注意事项.md")
    s = s.replace("references/错题本.md", "references/防错/错题本.md")
    s = s.replace("references/流程封装素材.md", "references/流程/流程封装素材.md")
    s = s.replace("references/流程.md", "references/流程/流程.md")
    p.write_text(s, encoding="utf-8")

# 流程-详细版里的相对引用
p = root / "流程" / "流程-详细版.md"
s = p.read_text(encoding="utf-8")
if "记一条到 `错题本.md`" in s:
    s = s.replace("记一条到 `错题本.md`", "记一条到 `../防错/错题本.md`")
    p.write_text(s, encoding="utf-8")

# 已安装 skill：同步 references
inst = pathlib.Path(r"C:\Users\28065\.dsh\skills\hardware-design-flow\references")
for d in ("防错", "流程"):
    (inst / d).mkdir(exist_ok=True)
for name, d in moves.items():
    src = root / d / name
    shutil.copyfile(src, inst / d / name)
    old = inst / name
    if old.exists(): old.unlink()
print("moved")
