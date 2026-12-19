const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const id = { projectId, schematicName: sch.name, pageName: page.name };
const out = [];
for (const [p1,p2,net] of [[ [660,1050],[670,1050],'VIN_RAW'], [ [620,1050],[600,1050],'VBAT'] ]) {
  const r = await eda.sch_SourcePrimitiveWire.add({ ...id, line: [p1,p2], net });
  out.push({net, ok: r.ok, err: r.ok ? null : JSON.stringify(r.error).slice(0,150)});
}
await eda.sch_SourceDocument.waitForPersistReady({ projectId }).catch(()=>{});
return out;
