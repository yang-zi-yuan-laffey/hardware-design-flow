from openpyxl import load_workbook
p = r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx"
wb = load_workbook(p, data_only=True)
print("工作表:", wb.sheetnames)
for name in wb.sheetnames:
    ws = wb[name]
    print(f"\n===== {name} ({ws.max_row} 行 x {ws.max_column} 列) =====")
    for row in ws.iter_rows(values_only=True):
        cells = [("" if v is None else str(v)) for v in row]
        if any(cells):
            print(" | ".join(cells))
