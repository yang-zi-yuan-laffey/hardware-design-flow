from openpyxl import load_workbook
wb = load_workbook(r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx")
ws = wb["BOM"]
for r in range(2, ws.max_row+1):
    d = ws.cell(r,1).value
    if d and (str(d).startswith("R") or str(d).startswith("C")):
        print(" | ".join(str(ws.cell(r,c).value) for c in (1,2,3,4,6,10)))
