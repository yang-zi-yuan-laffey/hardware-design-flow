
const items = [{"des": "U2", "pin": "1", "net": "SW", "x1": 260, "y1": 810, "x2": 200, "y2": 810}, {"des": "U2", "pin": "3", "net": "FB", "x1": 260, "y1": 790, "x2": 200, "y2": 790}, {"des": "U2", "pin": "4", "net": "VIN", "x1": 340, "y1": 790, "x2": 400, "y2": 790}, {"des": "U2", "pin": "6", "net": "OC", "x1": 340, "y1": 810, "x2": 400, "y2": 810}, {"des": "U1", "pin": "4", "net": "GND", "x1": 265, "y1": 2815, "x2": 130, "y2": 2815}, {"des": "U1", "pin": "6", "net": "V5", "x1": 265, "y1": 2795, "x2": 130, "y2": 2795}, {"des": "U1", "pin": "10", "net": "FAN_PWM", "x1": 265, "y1": 2755, "x2": 130, "y2": 2755}, {"des": "U1", "pin": "11", "net": "AUD_A", "x1": 335, "y1": 2755, "x2": 470, "y2": 2755}, {"des": "U1", "pin": "15", "net": "SWIO_R", "x1": 335, "y1": 2795, "x2": 470, "y2": 2795}, {"des": "U1", "pin": "17", "net": "AUD_B", "x1": 335, "y1": 2815, "x2": 470, "y2": 2815}, {"des": "U1", "pin": "19", "net": "UART_TX", "x1": 335, "y1": 2835, "x2": 470, "y2": 2835}, {"des": "U1", "pin": "20", "net": "UART_RX", "x1": 335, "y1": 2845, "x2": 470, "y2": 2845}, {"des": "D1", "pin": "2", "net": "FAN_M", "x1": 920, "y1": 3315, "x2": 980, "y2": 3315}, {"des": "D1", "pin": "1", "net": "V5", "x1": 920, "y1": 3295, "x2": 980, "y2": 3295}];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0]; const page = sch.page[0];
const id = { projectId, schematicName: sch.name, pageName: page.name };
let wireOk = 0, labelOk = 0; const fails = [];
for (const it of items) {
  const w = await eda.sch_SourcePrimitiveWire.add({ ...id, line: [[it.x1,it.y1],[it.x2,it.y2]], net: it.net });
  if (w.ok) wireOk++; else fails.push({ des: it.des, pin: it.pin, err: w.error });
  const l = await eda.sch_SourcePrimitiveAttribute.addNetLabel({ ...id, net: it.net, x: it.x2, y: it.y2 });
  if (l.ok) labelOk++;
}
try { await eda.sch_SourceDocument.waitForPersistReady({ projectId }); } catch (e) {}
return { total: items.length, wires: wireOk, labels: labelOk, fails };
