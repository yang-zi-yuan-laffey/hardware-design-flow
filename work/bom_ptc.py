from openpyxl import load_workbook, Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter
from collections import OrderedDict

p = r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx"
wb = load_workbook(p)
ws = wb["BOM"]
# 改 F1
for r in range(2, ws.max_row+1):
    if ws.cell(r,1).value == "F1":
        ws.cell(r,2).value = "PTC 0.5A 6V"
        ws.cell(r,3).value = "C207015"
        ws.cell(r,4).value = "0603"
        ws.cell(r,8).value = 0.50
        ws.cell(r,9).value = 0.50
        ws.cell(r,10).value = "Littelfuse 0603L050YR；VBAT 侧最高 4.35V，6V 足够"
        print("F1 已改")
# 重算合计
rows = []
total_row = None
for r in range(2, ws.max_row+1):
    if ws.cell(r,1).value == "合计":
        total_row = r; continue
    rows.append([ws.cell(r,c).value for c in range(1,11)])
total_qty = sum(x[4] for x in rows)
total_cost = round(sum((x[7] or 0)*(x[4] or 0) for x in rows), 2)
ws.cell(total_row,5).value = total_qty
ws.cell(total_row,9).value = total_cost

# 重建采购汇总
del wb["采购汇总"]
ws2 = wb.create_sheet("采购汇总")
ws2.append(["型号","立创编号","封装","数量","小计(元)","用在哪里"])
agg = OrderedDict()
for des, model, cid, pkg, qty, use, nec, price, sub, note in rows:
    k = (model, cid, pkg)
    a = agg.setdefault(k, {"q":0,"c":0.0,"u":[]})
    a["q"] += qty; a["c"] += price*qty
    if use not in a["u"]: a["u"].append(use)
for (model,cid,pkg),a in sorted(agg.items(), key=lambda x:-x[1]["c"]):
    ws2.append([model,cid,pkg,a["q"],round(a["c"],3),"、".join(a["u"])])
ws2.append(["合计","","",total_qty,total_cost,""])
fill = PatternFill("solid", fgColor="DDEBF7")
for c in ws2[1]: c.font = Font(bold=True); c.fill = fill
for c in ws2[ws2.max_row]: c.font = Font(bold=True)
for i,w in enumerate([18,14,14,10,12,40],1): ws2.column_dimensions[get_column_letter(i)].width = w
ws2.freeze_panes = "A2"
wb.save(p)
print("件数:", total_qty, "料号:", len(agg), "金额:", total_cost)

# 未购清单
wb2 = Workbook(); s1 = wb2.active; s1.title = "待购"
s1.append(["型号","立创编号","封装","数量","估价(元)","用途"])
for row in [
    ["FP6291","C18673","SOT-23-6",1,0.62,"升压 5V"],
    ["B5819W","C2943878","SOD-123",2,0.16,"升压续流 + 风扇续流"],
    ["2.2µH 1.28A","C52196373","3×3mm",1,0.18,"升压储能"],
    ["PTC 0.5A 6V","C207015","0603",1,0.50,"电池入口限流"],
    ["13.7kΩ 1%","C22793","0603",1,0.01,"反馈下"],
]:
    s1.append(row)
s1.append(["合计","","",5,1.47,""])
for c in s1[1]: c.font = Font(bold=True); c.fill = fill
for c in s1[6]: c.font = Font(bold=True)
for i,w in enumerate([18,14,14,8,10,20],1): s1.column_dimensions[get_column_letter(i)].width = w
out = r"D:\大肥鱼工作区\circuit\fan-board\待购清单.xlsx"
wb2.save(out)
print("待购清单已生成")
