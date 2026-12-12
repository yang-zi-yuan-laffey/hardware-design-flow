await eda.dmt_Project.waitForReady(undefined, 30000).catch(()=>false);
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 2500, r));
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3') || schs[0];
const page = sch.page[0];
const id = { projectId, schematicName: sch.name, pageName: page.name };
const des = ['R1','R2','C6','C9','C10','C11'];
const out = [];
for (const d of des) {
  const r = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: d });
  out.push(r.ok ? { d, name: r.value.name, x: r.value.x, y: r.value.y, props: Object.keys(r.value.properties||{}).length } : { d, err: r.error && r.error.code });
}
return { sch: sch.name, comps: out };