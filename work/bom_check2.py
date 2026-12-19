from openpyxl import load_workbook
wb = load_workbook(r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx")
ws = wb["采购汇总"]
for r in range(1, ws.max_row+1):
    print(" | ".join("" if ws.cell(r,c).value is None else str(ws.cell(r,c).value)[:40] for c in range(1,7)))
print("--- BOM sample ---")
ws = wb["BOM"]
for r in (3,5,11,22,31):
    print(" | ".join("" if ws.cell(r,c).value is None else str(ws.cell(r,c).value)[:50] for c in range(1,11)))
