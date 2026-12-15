import pathlib
files = [r"D:\大肥鱼工作区\circuit\SKILL.md",
         r"C:\Users\28065\.dsh\skills\hardware-design-flow\SKILL.md"]
for pth in files:
    p = pathlib.Path(pth); s = p.read_text(encoding="utf-8")
    anchor = "- **涉及测试时，电路图 + 接线图必须一起给，并附测试项**，不要只给其中一张，也别让用户拼着看"
    if "生成后必须渲染 PNG 回看" not in s:
        add = anchor + "\n- **生成后必须渲染 PNG 回看**：文本框不得遮挡电路图元，文本框与电路至少留 30px；地符号本身还要占 20–30px，别只按导线的末端算"
        s = s.replace(anchor, add)
        p.write_text(s, encoding="utf-8")
        print("SKILL 加自检规则:", pth)

for pth in [r"D:\大肥鱼工作区\circuit\references\工具注意事项.md",
            r"C:\Users\28065\.dsh\skills\hardware-design-flow\references\工具注意事项.md"]:
    p = pathlib.Path(pth); s = p.read_text(encoding="utf-8")
    if "文本框盖住电路" not in s:
        s = s.rstrip() + """

## 作图自检（SVG）

- 生成后**必须转 PNG 并用 read_image 看一遍**，不要只看代码
- 文本框不能盖住电路图元：地符号在导线末端还要再占 20–30px，文本框起点要留足
- 标签不要压在导线/元件上；标签间距别小于字高
- 面包板图：一列一个节点；跳线走空行（如 D/E 行），别穿过元件

"""
        p.write_text(s, encoding="utf-8")
        print("工具注意事项加自检:", pth)
