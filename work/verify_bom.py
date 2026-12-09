from openpyxl import load_workbook
p = r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx"
wb = load_workbook(p, data_only=False)
ws = wb["BOM"]
print("sheets:", wb.sheetnames)
print("rows:", ws.max_row, "cols:", ws.max_column)
total_qty = 0; total_amt = 0.0
for r in ws.iter_rows(min_row=2, max_row=ws.max_row-1, values_only=True):
    total_qty += r[3]; total_amt += r[6]
print(f"元件数={total_qty}  BOM小计={total_amt:.2f} 元")
last = [c.value for c in ws[ws.max_row]]
print("合计行:", last)
ws2 = wb["采购汇总"]
print("采购汇总行数:", ws2.max_row-1)
for r in ws2.iter_rows(min_row=2, max_row=5, values_only=True):
    print("  ", r)
