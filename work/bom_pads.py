from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter
from collections import OrderedDict

p = r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx"
wb = load_workbook(p)
ws = wb["BOM"]

# 删除 J1–J4 行（位号以 J 开头）
to_delete = [r for r in range(2, ws.max_row+1) if str(ws.cell(r,1).value or "").startswith("J")]
for r in reversed(to_delete):
    ws.delete_rows(r)

rows = []
total_row = None
for r in range(2, ws.max_row+1):
    v = ws.cell(r,1).value
    if v == "合计":
        total_row = r; continue
    rows.append([ws.cell(r,c).value for c in range(1,11)])

total_qty = sum(x[4] for x in rows)
total_cost = round(sum((x[7] or 0)*(x[4] or 0) for x in rows), 2)
if total_row:
    ws.cell(total_row,5).value = total_qty
    ws.cell(total_row,9).value = total_cost
    ws.cell(total_row,10).value = "不含 PCB/运费/WCH-Link；J1–J4 改为 PCB 焊盘，不采购"

# 重建采购汇总
if "采购汇总" in wb.sheetnames:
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
