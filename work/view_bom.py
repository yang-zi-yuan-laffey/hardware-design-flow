from openpyxl import load_workbook
for fn in ["BOM.xlsx", "待购清单.xlsx"]:
    wb = load_workbook(rf"D:\大肥鱼工作区\circuit\fan-board\{fn}")
    print("=====", fn, wb.sheetnames)
    for ws in wb.worksheets:
        print("--- sheet", ws.title, ws.max_row, ws.max_column)
        for row in ws.iter_rows(min_row=1, max_row=min(ws.max_row, 40), values_only=True):
            print(" | ".join("" if c is None else str(c) for c in row)[:300])
