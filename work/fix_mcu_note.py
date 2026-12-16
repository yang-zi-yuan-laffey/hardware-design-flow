import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\面包板测试计划.md")
s = p.read_text(encoding="utf-8")
s = s.replace("| **联合** | M1 + M2 + M3（+ MCU） | M1 输出 | 噪声耦合、整体功能 |",
              "| **联合** | M1 + M2 + M3 | M1 输出 | 噪声耦合、整体功能 |")
s = s.replace("M1 + M2 + M3 接在一起：",
              "M1 + M2 + M3 接在一起（**不含 MCU**；MCU 的算法在软件在环验证，实物留到 PCB 后）：")
p.write_text(s, encoding="utf-8")
print("ok")
