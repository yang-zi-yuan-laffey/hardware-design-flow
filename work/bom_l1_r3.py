from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter
from collections import OrderedDict

p = r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx"
wb = load_workbook(p)
ws = wb["BOM"]

for r in range(2, ws.max_row+1):
    d = ws.cell(r,1).value
    if d == "L1":
        ws.cell(r,2).value = "PIM201610S2R2MBCA"
        ws.cell(r,3).value = "待填"
        ws.cell(r,4).value = "2016 (2.0×1.6×1.0)"
        ws.cell(r,10).value = "一体成型；Isat 3.0A/2.8A，Irms 2.5/2.1A，DCR 120/130mΩ"
    if d == "R3":
        ws.cell(r,4).value = "0402"
        ws.cell(r,3).value = "待填"
        ws.cell(r,10).value = "已购 0402 封装"

# 重算合计
rows=[]; total_row=None
for r in range(2, ws.max_row+1):
    if ws.cell(r,1).value == "合计":
        total_row=r; continue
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
    k=(model,cid,pkg)
    a=agg.setdefault(k,{"q":0,"c":0.0,"u":[]})
    a["q"]+=qty; a["c"]+=price*qty
    if use not in a["u"]: a["u"].append(use)
for (model,cid,pkg),a in sorted(agg.items(), key=lambda x:-x[1]["c"]):
    ws2.append([model,cid,pkg,a["q"],round(a["c"],3),"、".join(a["u"])])
ws2.append(["合计","","",total_qty,total_cost,""])
fill=PatternFill("solid", fgColor="DDEBF7")
for c in ws2[1]: c.font=Font(bold=True); c.fill=fill
for c in ws2[ws2.max_row]: c.font=Font(bold=True)
for i,w in enumerate([20,14,20,10,12,40],1): ws2.column_dimensions[get_column_letter(i)].width=w
ws2.freeze_panes="A2"
wb.save(p)
print("BOM 已更新: L1→PIM201610S2R2MBCA, R3→0402")

# 待购清单标记已购
p2 = r"D:\大肥鱼工作区\circuit\fan-board\待购清单.xlsx"
wb2 = load_workbook(p2)
ws3 = wb2["待购"]
hdr = [c.value for c in ws3[1]]
if "状态" not in hdr:
    col = len(hdr)+1
    ws3.cell(1, col).value = "状态"
    ws3.cell(1, col).font = Font(bold=True)
    for r in range(2, ws3.max_row+1):
        if ws3.cell(r,1).value and ws3.cell(r,1).value != "合计":
            ws3.cell(r,col).value = "已购"
ws3.column_dimensions[get_column_letter(len(hdr)+1)].width = 8
wb2.save(p2)
print("待购清单已标记已购")
