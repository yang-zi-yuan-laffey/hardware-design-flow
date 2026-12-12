from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
from collections import defaultdict

R = [
 ("Q1","AO3401A","C5122001","SOT-23",1,"反接/反灌保护","必留",0.26,"P-MOS 30V/4.2A"),
 ("R1","100kΩ 1%","C25803","0603",1,"Q1 栅极下拉","必留",0.01,""),
 ("F1","PTC 0.5A 33V","C9900013173","1206",1,"短路限流","必留",0.30,""),
 ("C1","10µF 10V","C19702","0603",1,"输入滤波","必留",0.09,"基础库"),
 ("U2","FP6291","C18673","SOT-23-6",1,"升压 5V","必留",0.62,"Vfb=0.6V"),
 ("L1","2.2µH 1.28A","C52196373","3×3mm",1,"升压储能","必留",0.18,""),
 ("D2","B5819W","C2943878","SOD-123",1,"升压续流","必留",0.08,"40V/1A"),
 ("C2","10µF 25V","C15850","0805",1,"V5 主滤波","必留",0.07,""),
 ("R2","100kΩ 1%","C25803","0603",1,"反馈上","必留",0.01,""),
 ("R3","13.7kΩ 1%","C22793","0603",1,"反馈下","必留",0.01,"5.00V"),
 ("C3","1µF 50V","C15849","0603",1,"V5 高频","建议",0.02,""),
 ("C4","1µF 50V","C15849","0603",1,"触点A隔直","建议",0.02,""),
 ("C5","1µF 50V","C15849","0603",1,"触点B隔直","建议",0.02,""),
 ("R4","10kΩ","C25804","0603",1,"A路偏置","建议",0.01,""),
 ("R5","10kΩ","C25804","0603",1,"B路偏置","建议",0.01,""),
 ("R6","10kΩ","C25804","0603",1,"基准分压上","建议",0.01,""),
 ("R7","10kΩ","C25804","0603",1,"基准分压下","建议",0.01,""),
 ("C6","100nF","C14663","0603",1,"基准滤波","建议",0.01,""),
 ("C7","1nF","C44369","0603",1,"ADC A 抗混叠","可省",0.01,"不可换100nF"),
 ("C8","1nF","C44369","0603",1,"ADC B 抗混叠","可省",0.01,""),
 ("C9","100nF","C14663","0603",1,"FAN_M 吸收尖峰","建议",0.01,">1µF 会抹平 PWM"),
 ("Q2","AO3400A","C700953","SOT-23",1,"风扇低边PWM","必留",0.22,"30V/5.2A"),
 ("R8","100Ω","C22775","0603",1,"Q2 栅极电阻","建议",0.01,""),
 ("R9","10kΩ","C25804","0603",1,"Q2 栅极下拉","必留",0.01,""),
 ("D1","B5819W","C2943878","SOD-123",1,"风扇续流","必留",0.08,"40V/1A"),
 ("C10","100nF","C14663","0603",1,"升压去耦","可省",0.01,""),
 ("U1","CH32V003F4U6","C5299908","QFN-20 3×3",1,"主控","必留",1.07,""),
 ("C11","100nF","C14663","0603",1,"主控去耦","必留",0.01,""),
 ("R10","100Ω","C22775","0603",1,"SWIO 串阻","建议",0.01,""),
 ("J1","XH2.54-2P","C9900004348","XH2.54-2P",1,"听筒触点","必留",1.50,""),
 ("J2","XH2.54-2P","C9900004348","XH2.54-2P",1,"电池","必留",1.50,""),
 ("J3","3P_2.54MM_WOTIE","C9900004258","XH2.54-3P",1,"风扇","必留",1.60,""),
 ("J4","XH2.54-5P","C9900017328","XH2.54-5P",1,"调试","必留",1.80,""),
]
wb=Workbook(); ws=wb.active; ws.title="BOM"
ws.append(["位号","型号","立创编号","封装","数量","作用","必要性","单价(估)","小计","备注"])
for r in R:
    ws.append([r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7],round(r[7]*r[4],3),r[8]])
ws.append(["合计","","","",sum(x[4] for x in R),"","","",round(sum(x[7]*x[4] for x in R),2),"不含 PCB/运费/WCH-Link"])
fill=PatternFill("solid",fgColor="DDEBF7"); thin=Side(style="thin",color="BFBFBF")
for c in ws[1]: c.font=Font(bold=True); c.fill=fill; c.alignment=Alignment(horizontal="center")
for row in ws.iter_rows(min_row=1,max_row=ws.max_row):
    for c in row: c.border=Border(left=thin,right=thin,top=thin,bottom=thin)
for c in ws[ws.max_row]: c.font=Font(bold=True)
for i,w in enumerate([7,16,13,13,7,18,9,10,10,20],1): ws.column_dimensions[get_column_letter(i)].width=w
ws.freeze_panes="A2"
colors={"必留":"C6EFCE","建议":"FFEB9C","可省":"FFC7CE"}
for row in ws.iter_rows(min_row=2,max_row=ws.max_row-1):
    row[6].fill=PatternFill("solid",fgColor=colors.get(row[6].value,"FFFFFF"))
agg=defaultdict(lambda:[0,0.0,"",""])
for r in R:
    k=(r[1],r[2],r[3]); agg[k][0]+=r[4]; agg[k][1]+=r[7]*r[4]; agg[k][2]=r[5]; agg[k][3]=r[8]
ws2=wb.create_sheet("采购汇总")
ws2.append(["型号","立创编号","封装","数量","小计(元)","用途"])
for (m,cid,pkg),(q,a,u,n) in sorted(agg.items(),key=lambda x:-x[1][1]):
    ws2.append([m,cid,pkg,q,round(a,3),u])
ws2.append(["合计","","",sum(x[4] for x in R),round(sum(x[7]*x[4] for x in R),2),""])
for c in ws2[1]: c.font=Font(bold=True); c.fill=fill
for i,w in enumerate([16,13,13,10,12,18],1): ws2.column_dimensions[get_column_letter(i)].width=w
out=r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx"
wb.save(out)
print("件数:", sum(x[4] for x in R), "料号:", len(agg), "金额: %.2f" % sum(x[7]*x[4] for x in R))
