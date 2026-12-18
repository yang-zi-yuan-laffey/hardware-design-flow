import pathlib, shutil
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\references\规范\作图规范.md")
s = p.read_text(encoding="utf-8")
anchor = "- **触点/探头/测试点的连线必须落回面包板孔位**（例：从 E 行孔位引到箭头），不能悬在空中"
add = anchor + "\n- **接入孔要标圆点**：导线或元件引线接入面包板某个孔时，在该孔上画一个**与插孔同大（r=3.4）、同心、同导线颜色**的实心圆点（`scripts/pin_dots.py` 会自动扫描线端点/折点落在孔上的位置并叠加）。只为真正接入的孔画点，只是路过的孔不画"
assert anchor in s
s = s.replace(anchor, add)
old = "- [ ] 引线都落回孔位或节点（没有悬空）"
new = "- [ ] 每个接入孔都有同大同心、同色的圆点（没接入的孔不画）\n- [ ] 引线都落回孔位或节点（没有悬空）"
assert old in s
s = s.replace(old, new)
p.write_text(s, encoding="utf-8")
inst = pathlib.Path(r"C:\Users\28065\.dsh\skills\hardware-design-flow\references\规范\作图规范.md")
shutil.copyfile(p, inst)
print("spec updated")
