from openpyxl import load_workbook
for f in ["BOM.xlsx","待购清单.xlsx"]:
    p = r"D:\大肥鱼工作区\circuit\fan-board\\" + f
    try:
        wb = load_workbook(p, data_only=True)
    except Exception as e:
        print(f, "ERR", e); continue
    print("=====", f, wb.sheetnames)
    for name in wb.sheetnames:
        ws = wb[name]
        print("--", name)
        for row in ws.iter_rows(values_only=True):
            cells = ["" if v is None else str(v) for v in row]
            if any(cells): print(" | ".join(cells))
