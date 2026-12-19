from openpyxl import load_workbook
wb = load_workbook(r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx")
ws = wb["BOM"]
for r in range(1, ws.max_row+1):
    print(r, " | ".join("" if ws.cell(r,c).value is None else str(ws.cell(r,c).value)[:40] for c in range(1,11))[:220])
