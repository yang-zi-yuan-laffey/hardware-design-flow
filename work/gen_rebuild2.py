import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
data = json.loads((base/"pins2.json").read_text(encoding="utf-8-sig"))["value"]["comps"]
by_des = {x["d"]: x for x in data}

NET = {
 ("F1","1"): "VBAT", ("F1","2"): "VIN_RAW",
 ("Q1","3"): "VIN_RAW", ("Q1","2"): "VIN", ("Q1","1"): "Q1_G",
 ("R1","1"): "Q1_G", ("R1","2"): "GND",
 ("C1","1"): "VIN", ("C1","2"): "GND",
 ("L1","1"): "VIN", ("L1","2"): "SW",
 ("U2","1"): "SW", ("U2","2"): "GND", ("U2","3"): "FB", ("U2","4"): "VIN", ("U2","5"): "VIN", ("U2","6"): "OC",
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
 ("D1","2"): "FAN_M", ("D1","1"): "V5",
 ("C9","1"): "V5", ("C9","2"): "FAN_M",
 ("C10","1"): "V5", ("C10","2"): "GND",
 ("R10","1"): "SWIO_R", ("R10","2"): "SWIO_DBG",
 ("U1","4"): "GND", ("U1","6"): "V5", ("U1","10"): "FAN_PWM",
 ("U1","11"): "AUD_A", ("U1","15"): "SWIO_R", ("U1","17"): "AUD_B",
 ("U1","19"): "UART_TX", ("U1","20"): "UART_RX",
}

items = []
for des, info in by_des.items():
    cx, cy = info["x"], info["y"]
    for idx, pin in enumerate(info["pins"]):
        net = NET.get((des, pin["n"]))
        if not net: continue
        px, py = pin["x"], pin["y"]
        dx = 1 if px > cx else (-1 if px < cx else 0)
        dy = 1 if py > cy else (-1 if py < cy else 0)
        if dx != 0 and dy != 0:
            dy = 0
        if dx == 0 and dy == 0:
            dy = 1
        length = 30 if des != "U1" else 40 + (idx % 5) * 22
        items.append({"des": des, "pin": pin["n"], "net": net,
                      "x1": px, "y1": py, "x2": px + dx*length, "y2": py + dy*length})

(base/"wires2.json").write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")
print("连接点:", len(items), "网络:", len({i['net'] for i in items}))

js = f'''
const items = {json.dumps(items, ensure_ascii=False)};
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic2') || schs[schs.length-1];
const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};
let w = 0, l = 0; const fails = [];
for (const it of items) {{
  const a = await eda.sch_SourcePrimitiveWire.add({{ ...id, line: [[it.x1,it.y1],[it.x2,it.y2]], net: it.net }});
  if (a.ok) w++; else fails.push({{ d: it.des, p: it.pin, err: a.error }});
  const b = await eda.sch_SourcePrimitiveAttribute.addNetLabel({{ ...id, net: it.net, x: it.x2, y: it.y2 }});
  if (b.ok) l++;
}}
await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}).catch(()=>{{}});
return {{ total: items.length, wires: w, labels: l, fails: fails.slice(0,5) }};
'''
(base/"rebuild2.js").write_text(js, encoding="utf-8")
print("written rebuild2.js")
