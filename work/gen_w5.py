import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
d = json.loads((base/"pins5.json").read_text(encoding="utf-8-sig"))
lst = d if isinstance(d, list) else d["value"]
by_des = {x["d"]: x for x in lst}

NET = {
 ("F1","1"): "VBAT", ("F1","2"): "VIN_RAW",
 ("Q1","3"): "VIN_RAW", ("Q1","2"): "VIN", ("Q1","1"): "Q1_G",
 ("R1","1"): "Q1_G", ("R1","2"): "GND",
 ("C1","1"): "VIN", ("C1","2"): "GND",
 ("L1","1"): "VIN", ("L1","2"): "SW",
 ("U2","1"): "SW", ("U2","2"): "GND", ("U2","3"): "FB", ("U2","4"): "VIN", ("U2","5"): "VIN",
 ("D2","2"): "SW", ("D2","1"): "V5",
 ("C2","1"): "V5", ("C2","2"): "GND",
 ("R2","1"): "V5", ("R2","2"): "FB",
 ("R3","1"): "FB", ("R3","2"): "GND",
 ("C3","1"): "V5", ("C3","2"): "GND",
 ("C4","1"): "SPK_A", ("C4","2"): "AUD_A",
 ("C5","1"): "SPK_B", ("C5","2"): "AUD_B",
 ("R4","1"): "AUD_A", ("R4","2"): "BIAS",
 ("R5","1"): "AUD_B", ("R5","2"): "BIAS",
 ("R6","1"): "V5", ("R6","2"): "BIAS",
 ("R7","1"): "BIAS", ("R7","2"): "GND",
 ("C6","1"): "BIAS", ("C6","2"): "GND",
 ("C7","1"): "AUD_A", ("C7","2"): "GND",
 ("C8","1"): "AUD_B", ("C8","2"): "GND",
 ("R8","1"): "FAN_PWM", ("R8","2"): "Q2_G",
 ("R9","1"): "Q2_G", ("R9","2"): "GND",
 ("Q2","1"): "Q2_G", ("Q2","2"): "GND", ("Q2","3"): "FAN_M",
 # D1 修正：1=A → FAN_M，3=K → V5
 ("D1","1"): "FAN_M", ("D1","3"): "V5",
 ("C9","1"): "V5", ("C9","2"): "FAN_M",
 ("C10","1"): "V5", ("C10","2"): "GND",
 ("R10","1"): "SWIO_R", ("R10","2"): "SWIO_DBG",
 ("U1","4"): "GND", ("U1","6"): "V5", ("U1","10"): "FAN_PWM",
 ("U1","11"): "AUD_A", ("U1","15"): "SWIO_R", ("U1","17"): "AUD_B",
 ("U1","19"): "UART_TX", ("U1","20"): "UART_RX", ("U1","21"): "GND",
 # 连接器
 ("J1","1"): "SPK_A", ("J1","2"): "SPK_B",
 ("J2","1"): "VBAT", ("J2","2"): "GND",
 ("J3","1"): "V5", ("J3","2"): "FAN_M",
 ("J4","1"): "VBAT", ("J4","2"): "GND", ("J4","3"): "SWIO_DBG", ("J4","4"): "UART_TX", ("J4","5"): "UART_RX",
}

items = []
for des, info in by_des.items():
    cx, cy = info["x"], info["y"]
    pins = info["pins"]
    left = sorted([p for p in pins if p["x"] < cx], key=lambda p: -p["y"])
    right = sorted([p for p in pins if p["x"] > cx], key=lambda p: -p["y"])
    order = {}
    for i,p in enumerate(left):  order[p["n"]] = (i, -1)
    for i,p in enumerate(right): order[p["n"]] = (i, +1)
    for pin in pins:
        net = NET.get((des, pin["n"]))
        if not net: continue
        px, py = pin["x"], pin["y"]
        dx = 1 if px > cx else (-1 if px < cx else 0)
        dy = 1 if py > cy else (-1 if py < cy else 0)
        if dx != 0 and dy != 0: dy = 0
        if des == "U1" and pin["n"] in order:
            idx, side = order[pin["n"]]
            dx = side if side != 0 else dx
            length = 34 + 30 * idx
        else:
            if dx == 0 and dy == 0: dy = 1
            length = 34
        items.append({"des":des,"pin":pin["n"],"net":net,"x1":px,"y1":py,"x2":px+dx*length,"y2":py+dy*length})

(base/"wires5.json").write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")

js = f'''
const items = {json.dumps(items, ensure_ascii=False)};
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};
let w=0,l=0; const fails=[];
for (const it of items) {{
  const a = await eda.sch_SourcePrimitiveWire.add({{ ...id, line: [[it.x1,it.y1],[it.x2,it.y2]], net: it.net }});
  if (a.ok) w++; else fails.push({{d:it.des,p:it.pin,e:a.error&&a.error.code}});
  const b = await eda.sch_SourcePrimitiveAttribute.addNetLabel({{ ...id, net: it.net, x: it.x2, y: it.y2 }});
  if (b.ok) l++;
}}
await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}).catch(()=>{{}});
return {{ total: items.length, wires: w, labels: l, fails: fails.slice(0,5) }};
'''
(base/"rebuild7_wires.js").write_text(js, encoding="utf-8")
print("连接点:", len(items))
from collections import Counter
c = Counter(i["net"] for i in items)
print(dict(sorted(c.items())))
