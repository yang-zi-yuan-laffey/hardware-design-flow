from openpyxl import load_workbook
p = r"D:\大肥鱼工作区\circuit\fan-board\待购清单.xlsx"
wb = load_workbook(p)
ws = wb["待购"]
# 合计行：数量应为 6（1+2+1+1+1），之前写成了 5
for r in range(2, ws.max_row+1):
    if ws.cell(r,1).value == "合计":
        ws.cell(r,4).value = 6
        print("修正合计数量 ->", ws.cell(r,4).value, "金额 ->", ws.cell(r,5).value)
wb.save(p)
