from openpyxl import load_workbook
fn = r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx"
wb = load_workbook(fn)
ws = wb["BOM"]
for r in range(1, ws.max_row+1):
    if str(ws.cell(r,1).value).strip() in ("C9","合计"):
        print("BOM row", r, [ws.cell(r,c).value for c in range(1,11)])
ws2 = wb["采购汇总"]
for r in range(1, ws2.max_row+1):
    v = str(ws2.cell(r,1).value)
    if "10µF" in v or "100nF" in v or "合计" in v:
        print("汇总 row", r, [ws2.cell(r,c).value for c in range(1,7)])
