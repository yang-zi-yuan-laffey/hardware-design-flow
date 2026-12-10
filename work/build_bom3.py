from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
from collections import defaultdict

R = [
 ("Q1","AO3401A","SOT-23",1,"反接/反灌保护","必留","—",0.15,"P-MOS"),
 ("R1","100kΩ 1%","0603",1,"Q1 栅极下拉","必留","—",0.01,""),
 ("F1","PTC 0.5A ≥12V","1206",1,"短路限流","必留","—",0.28,"1206 保证耐压"),
 ("C1","10µF 16V X5R","0603",1,"输入端滤波","必留","—",0.05,""),
 ("U2","FP6291","SOT-23-6",1,"升压 5V","必留","砍升压",0.60,"Vfb=0.6V"),
 ("L1","2.2µH ≥1A","3×3mm",1,"升压储能","必留","砍升压",0.15,""),
 ("D2","B5819W","SOD-123",1,"升压续流肖特基","必留","—",0.08,"异步升压必需"),
 ("C2","10µF 10V","0805",1,"升压输出滤波","必留","砍升压",0.06,""),
 ("C3","1µF 16V","0603",1,"升压输出高频","建议","砍升压",0.02,""),
 ("R2","100kΩ 1%","0603",1,"反馈上分压","必留","砍升压",0.01,""),
 ("R3","13.7kΩ 1%","0603",1,"反馈下分压","必留","砍升压",0.01,"5.0V(E96值)"),
 ("C4","1µF 16V","0603",1,"触点A隔直","建议","—",0.02,""),
 ("C5","1µF 16V","0603",1,"触点B隔直","建议","单端改法",0.02,""),
 ("R4","10kΩ","0603",1,"A路偏置2.5V","建议","—",0.01,""),
 ("R5","10kΩ","0603",1,"B路偏置2.5V","建议","单端改法",0.01,""),
 ("R6","10kΩ","0603",1,"基准分压上","建议","—",0.01,""),
 ("R7","10kΩ","0603",1,"基准分压下","建议","—",0.01,""),
 ("C6","100nF 16V","0603",1,"基准滤波","建议","—",0.01,""),
 ("C7","1nF","0603",1,"ADC A 抗混叠","可省","砍抗混叠",0.01,"不能换100nF"),
 ("C8","1nF","0603",1,"ADC B 抗混叠","可省","砍抗混叠",0.01,""),
 ("Q2","AO3400A","SOT-23",1,"风扇低边PWM","必留","—",0.15,""),
 ("R8","100Ω","0603",1,"Q2 栅极电阻","建议","—",0.01,""),
 ("R9","10kΩ","0603",1,"Q2 栅极下拉","必留","—",0.01,"防上电误开"),
 ("D1","BAT54","SOT-23",1,"续流二极管","必留","—",0.10,""),
 ("C9","10µF 10V","0805",1,"风扇旁路","必留","—",0.06,"无刷需滤波"),
 ("C10","100nF","0603",1,"升压去耦","可省","去耦精简",0.01,""),
 ("U1","CH32V003F4U6","QFN-20 3×3",1,"主控","必留","—",1.07,"C5299908"),
 ("C11","100nF","0603",1,"主控去耦","建议","—",0.01,""),
 ("R10","100Ω","0603",1,"SWIO 串阻","建议","—",0.01,"保护 WCH-Link"),
]

wb=Workbook(); ws=wb.active; ws.title="BOM"
head=["位号","型号/规格","封装","数量","作用","必要性","压缩归属","单价(估)","小计","备注"]
ws.append(head)
for r in R:
    ws.append([r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7],round(r[7]*r[3],3),r[8]])
ws.append(["合计","","",sum(x[3] for x in R),"","","","",round(sum(x[7]*x[3] for x in R),2),"不含 PCB/运费/WCH-Link"])

fill=PatternFill("solid",fgColor="DDEBF7"); thin=Side(style="thin",color="BFBFBF")
for c in ws[1]: c.font=Font(bold=True); c.fill=fill; c.alignment=Alignment(horizontal="center")
for row in ws.iter_rows(min_row=1,max_row=ws.max_row):
    for c in row: c.border=Border(left=thin,right=thin,top=thin,bottom=thin)
for c in ws[ws.max_row]: c.font=Font(bold=True)
for i,w in enumerate([7,18,13,7,18,9,12,11,10,22],1): ws.column_dimensions[get_column_letter(i)].width=w
ws.freeze_panes="A2"
colors={"必留":"C6EFCE","建议":"FFEB9C","可省":"FFC7CE"}
for row in ws.iter_rows(min_row=2,max_row=ws.max_row-1):
    row[5].fill=PatternFill("solid",fgColor=colors.get(row[5].value,"FFFFFF"))

agg=defaultdict(lambda:[0,0.0,""])
for r in R:
    k=(r[1],r[2]); agg[k][0]+=r[3]; agg[k][1]+=r[7]*r[3]; agg[k][2]=r[4]
ws2=wb.create_sheet("采购汇总")
ws2.append(["型号/规格","封装","总数量","小计(元)","用途"])
for (m,p),(q,a,u) in sorted(agg.items(),key=lambda x:-x[1][1]): ws2.append([m,p,q,round(a,3),u])
ws2.append(["合计","",sum(x[3] for x in R),round(sum(x[7]*x[3] for x in R),2),""])
for c in ws2[1]: c.font=Font(bold=True); c.fill=fill
for i,w in enumerate([18,13,10,12,20],1): ws2.column_dimensions[get_column_letter(i)].width=w

ws3=wb.create_sheet("压缩方案")
ws3.append(["方案","省下元件","省下件数","代价"])
ws3.append(["① 去耦精简","C10","1","高频噪声略增"])
ws3.append(["② 前端改单端","C5, R5","2","信号幅度减半，抗共模变差"])
ws3.append(["③ 砍升压改直供","U2, L1, C2, C3, R2, R3","6","转速随电量漂移"])
ws3.append(["④ 砍抗混叠","C7, C8","2","ADC 采样时间要加长"])
ws3.append(["全砍合计","去重后 11 件","11 → 剩 17 件","功能降级明显，不建议"])
for c in ws3[1]: c.font=Font(bold=True); c.fill=fill
for i,w in enumerate([18,26,14,42],1): ws3.column_dimensions[get_column_letter(i)].width=w

ws4=wb.create_sheet("已核实")
ws4.append(["#","项","结论","来源"])
ws4.append([1,"FP6291 反馈基准","0.6V；R2/R3=100k/13.7k → 5.00V","Feeling 数据手册"])
ws4.append([2,"CH32V003 工作电压","2.7–5.5V，5V 直供成立，无需 LDO","数据手册"]) 
ws4.append([3,"ADC 位数","10 bit（不是 12 bit）","立创/官方手册"])
ws4.append([4,"SWIO","PD1，QFN-20 第 15 脚","官方引脚表"])
ws4.append([5,"串口","TX=PD5(19) / RX=PD6(20)","官方引脚表"])
ws4.append([6,"采样率","16 kHz；8 kHz 时 2k/6k 混叠（仿真验证）","3.2 软件在环"])
ws4.append([7,"WCH-Link 电平","调试时用 3.3V 供电 + R10 串阻","用户核实 + 规避设计"])
for c in ws4[1]: c.font=Font(bold=True); c.fill=fill
for i,w in enumerate([5,22,52,30],1): ws4.column_dimensions[get_column_letter(i)].width=w

out=r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx"
wb.save(out)
print("saved", sum(x[3] for x in R), "件", len(agg), "料号 %.2f 元" % sum(x[7]*x[3] for x in R))
