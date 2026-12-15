import pathlib
for pth in [r"D:\大肥鱼工作区\circuit\SKILL.md",
            r"C:\Users\28065\.dsh\skills\hardware-design-flow\SKILL.md"]:
    p = pathlib.Path(pth)
    s = p.read_text(encoding="utf-8")
    if "电路图和接线图" not in s:
        anchor = "- 图里要有：位号与元件值、节点名、面包板的列号/行、测量点与判据"
        add = anchor + "\n- **涉及测试时，电路图 + 接线图必须一起给，并附测试项**，不要只给其中一张，也别让用户拼着看"
        s = s.replace(anchor, add)
        p.write_text(s, encoding="utf-8")
        print("ok", pth)
