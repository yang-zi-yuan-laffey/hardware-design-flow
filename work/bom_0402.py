from openpyxl import load_workbook
fn = r"D:\大肥鱼工作区\circuit\fan-board\BOM.xlsx"
wb = load_workbook(fn)
ws = wb["BOM"]
n = 0
for r in range(2, ws.max_row+1):
    d = ws.cell(r,1).value
    if d and (str(d).startswith("R") or str(d).startswith("C")) and str(d) != "合计":
        ws.cell(r,4).value = "0402"
        ws.cell(r,3).value = "待填"
        note = ws.cell(r,10).value or ""
        if "0402" not in str(note):
            ws.cell(r,10).value = (str(note) + "；" if note else "") + "封装改 0402，料号待重新选"
        n += 1
print("BOM rows changed:", n)
ws2 = wb["采购汇总"]
m = 0
for r in range(2, ws2.max_row+1):
    v = str(ws2.cell(r,1).value)
    if v == "合计" or v == "None": continue
    if any(k in v for k in ("Ω","µF","10µF","100nF","1nF")) or v.startswith("1"):
        if "PTC" in v or "2.2" in v or "B5819" in v or "FP6291" in v or "CH32" in v or "AO34" in v or "PIM" in v:
            continue
        ws2.cell(r,3).value = "0402"
        ws2.cell(r,2).value = "待填"
        m += 1
print("汇总 rows changed:", m)
wb.save(fn)

import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\布局规划.md")
s = p.read_text(encoding="utf-8")
s = s.replace("- C9 用 0603 MLCC（C19702，无极性）还是电解（要标极性）",
              "- 全部阻容（R/C）**封装统一 0402**（用户 2026-12-19 定）；C9 用 0402 MLCC 10µF（无极性）")
p.write_text(s, encoding="utf-8")
print("plan updated")
