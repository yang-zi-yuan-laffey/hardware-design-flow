const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const id = { projectId, schematicName: sch.name, pageName: page.name };
const plan = { C1:'C36626211', C2:'C36626211', C9:'C36626211', C3:'C5137499', C4:'C5137499', C5:'C5137499', C6:'C513772', C10:'C513772', C11:'C513772', C7:'C6594353', C8:'C6594353', R1:'C2096413', R2:'C2096413', R4:'C851816', R5:'C851816', R6:'C851816', R7:'C851816', R9:'C851816', R8:'C82865', R10:'C82865', R3:'C2076881', F1:'C207015' };
const codes = [...new Set(Object.values(plan))];
const devs = await eda.lib_Device.getByLcscIds(codes);
const byCode = {};
for (const d of devs) byCode[d.otherProperty['Supplier Part']] = d;
const results = [];
for (const [des, code] of Object.entries(plan)) {
  const d = byCode[code];
  if (!d) { results.push({des, err:'no device'}); continue; }
  const g = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: des });
  if (!g.ok) { results.push({des, err:'get fail ' + JSON.stringify(g.error).slice(0,120)}); continue; }
  const r = await eda.sch_SourcePrimitiveComponent.replace({ ...id, primitiveId: g.value.primitiveId, libraryUuid: d.libraryUuid, name: d.name });
  results.push({des, code, name: d.name, ok: r.ok, err: r.ok ? undefined : JSON.stringify(r.error).slice(0,160)});
}
await eda.sch_SourceDocument.waitForPersistReady({ projectId }).catch(()=>{});
return results;
