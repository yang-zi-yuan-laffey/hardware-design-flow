from openpyxl import load_workbook
fn = r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx"
wb = load_workbook(fn); ws = wb["BOM"]
m = {'C1':'C36626211','C2':'C36626211','C9':'C36626211','C3':'C5137499','C4':'C5137499','C5':'C5137499','C6':'C513772','C10':'C513772','C11':'C513772','C7':'C6594353','C8':'C6594353','R1':'C2096413','R2':'C2096413','R4':'C851816','R5':'C851816','R6':'C851816','R7':'C851816','R9':'C851816','R8':'C82865','R10':'C82865','R3':'C2076881','L1':'C53514757'}
for r in range(2, ws.max_row+1):
    d = str(ws.cell(r,1).value or '')
    if d in m:
        ws.cell(r,3).value = m[d]
        note = str(ws.cell(r,10).value or '')
        if '已选 0402' not in note:
            ws.cell(r,10).value = (note + '；' if note else '') + '0402 已选料'
ws2 = wb["采购汇总"]
for r in range(2, ws2.max_row+1):
    v = str(ws2.cell(r,1).value or '')
    if v == '合计' or not v: continue
    if '10µF' in v: ws2.cell(r,2).value = 'C36626211'
    elif '1µF' in v: ws2.cell(r,2).value = 'C5137499'
    elif '100nF' in v: ws2.cell(r,2).value = 'C513772'
    elif v == '1nF': ws2.cell(r,2).value = 'C6594353'
    elif v.startswith('100k'): ws2.cell(r,2).value = 'C2096413'
    elif v == '10kΩ': ws2.cell(r,2).value = 'C851816'
    elif v == '100Ω': ws2.cell(r,2).value = 'C82865'
    elif v.startswith('13.7k'): ws2.cell(r,2).value = 'C2076881'
    elif 'PIM201610' in v: ws2.cell(r,2).value = 'C53514757'
wb.save(fn)
print("bom codes updated")
