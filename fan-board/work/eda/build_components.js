
const items = [{"des": "Q1", "cid": "C5122001", "x": 300, "y": 300}, {"des": "R1", "cid": "C25803", "x": 900, "y": 300}, {"des": "F1", "cid": "C9900013173", "x": 1500, "y": 300}, {"des": "C1", "cid": "C19702", "x": 2100, "y": 300}, {"des": "U2", "cid": "C18673", "x": 300, "y": 800}, {"des": "L1", "cid": "C52196373", "x": 900, "y": 800}, {"des": "D2", "cid": "C2943878", "x": 1500, "y": 800}, {"des": "C2", "cid": "C15850", "x": 2100, "y": 800}, {"des": "R2", "cid": "C25803", "x": 300, "y": 1300}, {"des": "R3", "cid": "C22793", "x": 900, "y": 1300}, {"des": "C3", "cid": "C15849", "x": 1500, "y": 1300}, {"des": "C4", "cid": "C15849", "x": 2100, "y": 1300}, {"des": "R4", "cid": "C25804", "x": 300, "y": 1800}, {"des": "R5", "cid": "C25804", "x": 900, "y": 1800}, {"des": "C5", "cid": "C15849", "x": 1500, "y": 1800}, {"des": "C6", "cid": "C14663", "x": 2100, "y": 1800}, {"des": "R6", "cid": "C25804", "x": 300, "y": 2300}, {"des": "R7", "cid": "C25804", "x": 900, "y": 2300}, {"des": "C7", "cid": "C44369", "x": 1500, "y": 2300}, {"des": "C8", "cid": "C44369", "x": 2100, "y": 2300}, {"des": "U1", "cid": "C5299908", "x": 300, "y": 2800}, {"des": "Q2", "cid": "C700953", "x": 1500, "y": 2800}, {"des": "R8", "cid": "C22775", "x": 2100, "y": 2800}, {"des": "R9", "cid": "C25804", "x": 300, "y": 3300}, {"des": "D1", "cid": "C2931736", "x": 900, "y": 3300}, {"des": "C9", "cid": "C15850", "x": 1500, "y": 3300}, {"des": "C10", "cid": "C14663", "x": 2100, "y": 3300}, {"des": "C11", "cid": "C14663", "x": 300, "y": 3800}, {"des": "R10", "cid": "C22775", "x": 900, "y": 3800}];
const p = await eda.dmt_Project.getCurrentProjectInfo();
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0];
const page = sch.page[0];
const projectId = p ? p.uuid : null;
if (!projectId) return { error: 'no projectId' };
const id = { projectId, schematicName: sch.name, pageName: page.name };

const results = [];
for (const it of items) {
  try {
    const r = await eda.lib_Device.searchByProperties({ supplierId: it.cid }, undefined, undefined, undefined, 1, 1);
    const dev = (r||[])[0];
    if (!dev) { results.push({ des: it.des, error: 'device not found' }); continue; }
    const res = await eda.sch_SourcePrimitiveComponent.add({
      ...id, libraryUuid: '0819f05c4eef4c71ace90d822a990e87',
      name: dev.name, x: it.x, y: it.y, designator: it.des, rotation: 0,
    });
    results.push({ des: it.des, name: dev.name, ok: res.ok, err: res.ok ? null : res.error });
  } catch (e) {
    results.push({ des: it.des, error: String(e && e.message || e) });
  }
}
const okCount = results.filter(r => r.ok).length;
return { total: items.length, ok: okCount, fails: results.filter(r => !r.ok) };
