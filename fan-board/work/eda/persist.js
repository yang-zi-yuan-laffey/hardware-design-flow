const p = await eda.dmt_Project.getCurrentProjectInfo();
const projectId = p ? p.uuid : null;
let persist = null;
try { persist = await eda.sch_SourceDocument.waitForPersistReady({ projectId }); } catch(e) { persist = String(e && e.message || e); }
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 2000, r));
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0]; const page = sch.page[0];
const q1 = await eda.sch_SourcePrimitiveComponent.get({ projectId, schematicName: sch.name, pageName: page.name, designator: 'Q1' });
return { projectId, persist: JSON.parse(JSON.stringify(persist)), q1ok: q1.ok, q1: q1.ok ? { des: q1.value.designator, name: q1.value.name, pins: (q1.value.pins||[]).map(x => ({ n: x.pinNumber, x: x.x, y: x.y })) } : q1.error };