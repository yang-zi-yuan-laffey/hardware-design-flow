from openpyxl import load_workbook
fn = r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx"
wb = load_workbook(fn)
ws = wb["BOM"]
ws.cell(22,2).value = "10µF 10V"
ws.cell(22,3).value = "C19702"
ws.cell(22,4).value = "0603"
ws.cell(22,6).value = "风扇电压平滑"
ws.cell(22,8).value = 0.08
ws.cell(22,9).value = 0.08
ws.cell(22,10).value = "面包板实测：100nF 时 50% 不转；10µF 后能转（50%≈满速）；与 C1/C2 同料"
ws.cell(31,9).value = 3.46

ws2 = wb["采购汇总"]
ws2.cell(8,4).value = 3
ws2.cell(8,5).value = 0.24
ws2.cell(8,6).value = "输入滤波、V5 主滤波、风扇电压平滑"
ws2.cell(12,4).value = 3
ws2.cell(12,5).value = 0.03
ws2.cell(12,6).value = "基准滤波、升压去耦、主控去耦"
ws2.cell(17,5).value = 3.46
wb.save(fn)
print("bom saved")
