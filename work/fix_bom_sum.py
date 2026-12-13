from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter
from collections import OrderedDict

p = r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx"
wb = load_workbook(p)
ws = wb["BOM"]
rows = []
for r in ws.iter_rows(min_row=2, max_row=ws.max_row-1, values_only=True):
    if r[0] == "合计": continue
    rows.append(r)

agg = OrderedDict()
for des, model, cid, pkg, qty, use, nec, price, sub, note in rows:
    k = (model, cid, pkg)
    if k not in agg:
        agg[k] = {"qty": 0, "cost": 0.0, "uses": [], "nec": set()}
    a = agg[k]
    a["qty"] += qty
    a["cost"] += price * qty
    if use not in a["uses"]:
        a["uses"].append(use)
    a["nec"].add(nec)

# 重建采购汇总
del wb["采购汇总"]
ws2 = wb.create_sheet("采购汇总")
ws2.append(["型号", "立创编号", "封装", "数量", "小计(元)", "用在哪里"])
for (model, cid, pkg), a in sorted(agg.items(), key=lambda x: -x[1]["cost"]):
    ws2.append([model, cid, pkg, a["qty"], round(a["cost"], 3), "、".join(a["uses"])])
ws2.append(["合计", "", "", sum(a["qty"] for a in agg.values()),
            round(sum(a["cost"] for a in agg.values()), 2), ""])

fill = PatternFill("solid", fgColor="DDEBF7")
for c in ws2[1]:
    c.font = Font(bold=True); c.fill = fill
for c in ws2[ws2.max_row]:
    c.font = Font(bold=True)
for i, w in enumerate([18, 14, 14, 10, 12, 40], 1):
    ws2.column_dimensions[get_column_letter(i)].width = w
ws2.freeze_panes = "A2"
wb.save(p)
print("采购汇总已重建")
for row in ws2.iter_rows(values_only=True):
    print(" | ".join("" if v is None else str(v) for v in row))
