from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

rows = [
 ("Q1","AO3401A","SOT-23",1,"反接 / 反灌保护",0.15,"P-MOS"),
 ("R1","100kΩ 1%","0603",1,"Q1 栅极下拉",0.01,""),
 ("F1","PTC 0.5A","0603",1,"短路限流",0.25,"保持 0.5A / 跳闸 1.0A"),
 ("C1","10µF 16V X5R","0603",1,"输入端滤波",0.05,""),
 ("U2","FP6291","SOT-23-6",1,"升压 5V",0.60,"反馈基准待核"),
 ("L1","2.2µH ≥1A","3×3mm",1,"升压储能",0.15,""),
 ("C2","10µF 10V","0805",1,"升压输出滤波",0.06,""),
 ("C3","1µF 16V","0603",1,"升压输出高频",0.02,""),
 ("R2","100kΩ 1%","0603",1,"反馈上分压",0.01,""),
 ("R3","13.6kΩ 1%","0603",1,"反馈下分压",0.01,"按 Vfb=0.6V 算"),
 ("C4","1µF 16V","0603",1,"触点 A 隔直",0.02,""),
 ("C5","1µF 16V","0603",1,"触点 B 隔直",0.02,""),
 ("R4","10kΩ","0603",1,"A 路偏置 2.5V",0.01,""),
 ("R5","10kΩ","0603",1,"B 路偏置 2.5V",0.01,""),
 ("R6","10kΩ","0603",1,"基准分压上",0.01,""),
 ("R7","10kΩ","0603",1,"基准分压下",0.01,""),
 ("C6","100nF 16V","0603",1,"基准滤波",0.01,""),
 ("C7","1nF","0603",1,"ADC A 抗混叠",0.01,"不能换 100nF"),
 ("C8","1nF","0603",1,"ADC B 抗混叠",0.01,"不能换 100nF"),
 ("Q2","AO3400A","SOT-23",1,"风扇低边 PWM",0.15,""),
 ("R8","100Ω","0603",1,"Q2 栅极电阻",0.01,""),
 ("R9","10kΩ","0603",1,"Q2 栅极下拉",0.01,""),
 ("D1","BAT54","SOT-23",1,"续流二极管",0.10,""),
 ("C9","10µF 10V","0805",1,"风扇旁路",0.06,""),
 ("C10","100nF","0603",1,"升压去耦",0.01,""),
 ("U1","CH32V003F4U6","QFN-20 3×3",1,"主控",1.07,"立创 C5299908"),
 ("C11","100nF","0603",1,"主控去耦",0.01,""),
]

wb = Workbook()
ws = wb.active
ws.title = "BOM"
head = ["位号","型号 / 规格","封装","数量","作用","单价(估,元)","小计(元)","备注"]
ws.append(head)
for r in rows:
    ws.append(list(r[:5]) + [r[5], round(r[5]*r[3],3), r[6]])

n = len(rows) + 1
ws.append(["合计","", "", sum(r[3] for r in rows), "", "", round(sum(r[5]*r[3] for r in rows),2), "不含 PCB / 运费 / WCH-Link"])

hdr_fill = PatternFill("solid", fgColor="DDEBF7")
thin = Side(style="thin", color="BFBFBF")
for c in ws[1]:
    c.font = Font(bold=True); c.fill = hdr_fill
    c.alignment = Alignment(horizontal="center")
for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
    for c in row:
        c.border = Border(left=thin, right=thin, top=thin, bottom=thin)
for c in ws[ws.max_row]:
    c.font = Font(bold=True)

widths = [7,18,13,7,20,12,10,26]
for i,w in enumerate(widths,1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = "A2"

ws2 = wb.create_sheet("采购汇总")
from collections import defaultdict
agg = defaultdict(lambda: [0,0,""])
for r in rows:
    k = (r[1], r[2])
    agg[k][0] += r[3]; agg[k][1] += r[5]*r[3]
    agg[k][2] = r[4]
ws2.append(["型号 / 规格","封装","总数量","小计(元)","用途"])
for (model,pkg),(q,amt,use) in sorted(agg.items(), key=lambda x:-x[1][1]):
    ws2.append([model,pkg,q,round(amt,3),use])
ws2.append(["合计","",sum(r[3] for r in rows),round(sum(r[5]*r[3] for r in rows),2),""])
for c in ws2[1]:
    c.font = Font(bold=True); c.fill = hdr_fill
for i,w in enumerate([18,13,10,12,20],1):
    ws2.column_dimensions[get_column_letter(i)].width = w

ws3 = wb.create_sheet("待核参数")
ws3.append(["#","待核项","为什么","核对了怎么改"])
ws3.append([1,"FP6291 反馈基准电压 (Vfb)","R2/R3 按 0.6V 算；若手册为 0.8V，分压比要重算","改 R3 阻值即可"])
ws3.append([2,"CH32V003F4U6 的 SWIO 引脚号","单线调试，接错无法烧录","按手册改调试焊盘定义"])
ws3.append([3,"CH32V003 5V 供电是否需外部元件","立创标 3.3V/5V，需确认手册有无附加条件","按手册补件或回退 LDO"])
ws3.append([4,"风扇 TACH 引脚定义","若要做转速读取需确认上拉与脉冲数","暂不做，保留焊盘"])
for c in ws3[1]:
    c.font = Font(bold=True); c.fill = hdr_fill
for i,w in enumerate([5,30,45,30],1):
    ws3.column_dimensions[get_column_letter(i)].width = w

out = r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx"
wb.save(out)
print("saved:", out)
print("元件总数:", sum(r[3] for r in rows))
print("BOM 小计: ¥%.2f" % sum(r[5]*r[3] for r in rows))
print("料号种类:", len(agg))
