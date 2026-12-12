from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
from collections import defaultdict

# 位号, 型号, C编号, 封装, 数量, 作用, 必要性, 压缩归属, 单价, 备注
R = [
 ("Q1","AO3401A","C5122001","SOT-23",1,"反接/反灌保护","必留","—",0.26,"P-MOS 30V/4.2A"),
 ("R1","100kΩ 1%","C25803","0603",1,"Q1 栅极下拉","必留","—",0.01,"基础库"),
 ("F1","PTC 0.5A 33V","C9900013173","1206",1,"短路限流","必留","—",0.30,"1206 保证耐压"),
 ("C1","10µF 16V","C19702","0603",1,"输入端滤波","必留","—",0.09,"基础库"),
 ("U2","FP6291","C18673","SOT-23-6",1,"升压 5V","必留","砍升压",0.62,"Vfb=0.6V"),
 ("L1","2.2µH 1.28A","C52196373","3×3mm",1,"升压储能","必留","砍升压",0.18,"GXNR3015S2R2MT"),
 ("D2","B5819W","C2943878","SOD-123",1,"升压续流肖特基","必留","—",0.08,"40V/1A"),
 ("C2","10µF 10V","C15850","0805",1,"升压输出滤波","必留","砍升压",0.07,"基础库"),
 ("C3","1µF 16V","C15849","0603",1,"升压输出高频","建议","砍升压",0.02,"基础库"),
 ("R2","100kΩ 1%","C25803","0603",1,"反馈上分压","必留","砍升压",0.01,""),
 ("R3","13.7kΩ 1%","C22793","0603",1,"反馈下分压","必留","砍升压",0.01,"5.00V"),
 ("C4","1µF 16V","C15849","0603",1,"触点A隔直","建议","—",0.02,""),
 ("C5","1µF 16V","C15849","0603",1,"触点B隔直","建议","单端改法",0.02,""),
 ("R4","10kΩ","C25804","0603",1,"A路偏置2.5V","建议","—",0.01,""),
 ("R5","10kΩ","C25804","0603",1,"B路偏置2.5V","建议","单端改法",0.01,""),
 ("R6","10kΩ","C25804","0603",1,"基准分压上","建议","—",0.01,""),
 ("R7","10kΩ","C25804","0603",1,"基准分压下","建议","—",0.01,""),
 ("C6","100nF","C14663","0603",1,"基准滤波","建议","—",0.01,""),
 ("C7","1nF","C44369","0603",1,"ADC A 抗混叠","可省","砍抗混叠",0.01,"不能换100nF"),
 ("C8","1nF","C44369","0603",1,"ADC B 抗混叠","可省","砍抗混叠",0.01,""),
 ("Q2","AO3400A","C700953","SOT-23",1,"风扇低边PWM","必留","—",0.22,"N-MOS 30V/5.2A"),
 ("R8","100Ω","C22775","0603",1,"Q2 栅极电阻","建议","—",0.01,""),
 ("R9","10kΩ","C25804","0603",1,"Q2 栅极下拉","必留","—",0.01,"防上电误开"),
 ("D1","BAT54","C2931736","SOT-23",1,"续流二极管","必留","—",0.12,"30V/200mA"),
 ("C9","10µF 10V","C15850","0805",1,"风扇旁路","必留","—",0.07,""),
 ("C10","100nF","C14663","0603",1,"升压去耦","可省","去耦精简",0.01,""),
 ("U1","CH32V003F4U6","C5299908","QFN-20 3×3",1,"主控","必留","—",1.07,"WCH 沁恒"),
 ("C11","100nF","C14663","0603",1,"主控去耦","建议","—",0.01,""),
 ("R10","100Ω","C22775","0603",1,"SWIO 串阻","建议","—",0.01,"保护 WCH-Link"),
]

wb=Workbook(); ws=wb.active; ws.title="BOM"
head=["位号","型号/规格","立创编号","封装","数量","作用","必要性","压缩归属","单价(估)","小计","备注"]
ws.append(head)
for r in R:
    ws.append([r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7],r[8],round(r[8]*r[4],3),r[9]])
ws.append(["合计","","","",sum(x[4] for x in R),"","","","",round(sum(x[8]*x[4] for x in R),2),"不含 PCB/运费/WCH-Link"])

fill=PatternFill("solid",fgColor="DDEBF7"); thin=Side(style="thin",color="BFBFBF")
for c in ws[1]: c.font=Font(bold=True); c.fill=fill; c.alignment=Alignment(horizontal="center")
for row in ws.iter_rows(min_row=1,max_row=ws.max_row):
    for c in row: c.border=Border(left=thin,right=thin,top=thin,bottom=thin)
for c in ws[ws.max_row]: c.font=Font(bold=True)
for i,w in enumerate([7,18,13,13,7,18,9,12,11,10,22],1): ws.column_dimensions[get_column_letter(i)].width=w
ws.freeze_panes="A2"
colors={"必留":"C6EFCE","建议":"FFEB9C","可省":"FFC7CE"}
for row in ws.iter_rows(min_row=2,max_row=ws.max_row-1):
    row[6].fill=PatternFill("solid",fgColor=colors.get(row[6].value,"FFFFFF"))

agg=defaultdict(lambda:[0,0.0,"",""])
for r in R:
    k=(r[1],r[2],r[3]); agg[k][0]+=r[4]; agg[k][1]+=r[8]*r[4]; agg[k][2]=r[5]; agg[k][3]=r[9]
ws2=wb.create_sheet("采购汇总")
ws2.append(["型号","立创编号","封装","数量","小计(元)","用途"])
for (m,cid,pkg),(q,a,u,note) in sorted(agg.items(),key=lambda x:-x[1][1]):
    ws2.append([m,cid,pkg,q,round(a,3),u])
ws2.append(["合计","","",sum(x[4] for x in R),round(sum(x[8]*x[4] for x in R),2),""])
for c in ws2[1]: c.font=Font(bold=True); c.fill=fill
for i,w in enumerate([18,13,13,10,12,20],1): ws2.column_dimensions[get_column_letter(i)].width=w

ws3=wb.create_sheet("压缩方案")
ws3.append(["方案","省下元件","省下件数","代价"])
ws3.append(["① 去耦精简","C10","1","高频噪声略增"])
ws3.append(["② 前端改单端","C5, R5","2","信号减半，抗共模变差"])
ws3.append(["③ 砍升压改直供","U2, L1, D2, C2, C3, R2, R3","7","转速随电量漂移"])
ws3.append(["④ 砍抗混叠","C7, C8","2","ADC 采样时间要加长"])
ws3.append(["全砍合计","去重后 12 件","12 → 剩 17 件","功能降级明显，不建议"])
for c in ws3[1]: c.font=Font(bold=True); c.fill=fill
for i,w in enumerate([18,26,14,42],1): ws3.column_dimensions[get_column_letter(i)].width=w

ws4=wb.create_sheet("已核实")
ws4.append(["#","项","结论","来源"])
ws4.append([1,"FP6291 反馈基准","0.6V；100k/13.7k → 5.00V","Feeling 数据手册"])
ws4.append([2,"CH32V003 工作电压","2.7–5.5V，5V 直供，无需 LDO","数据手册"])
ws4.append([3,"ADC 位数","10 bit","官方手册"])
ws4.append([4,"SWIO","PD1，QFN-20 第 15 脚","官方引脚表"])
ws4.append([5,"采样率","16 kHz（8k 时 2k/6k 混叠）","3.2 软件在环"])
ws4.append([6,"升压拓扑","异步，需外接 D2","FP6291 手册"])
ws4.append([7,"全部 17 个料号","已在立创库中查到对应 C 编号","EDA CLI 查询"])
for c in ws4[1]: c.font=Font(bold=True); c.fill=fill
for i,w in enumerate([5,24,46,30],1): ws4.column_dimensions[get_column_letter(i)].width=w

out=r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx"
wb.save(out)
print("saved:", sum(x[4] for x in R), "件", len(agg), "料号", "%.2f 元" % sum(x[8]*x[4] for x in R))
