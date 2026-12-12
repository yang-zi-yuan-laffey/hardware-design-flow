import pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
js = '''
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const id = { projectId, schematicName: sch.name, pageName: page.name };
const r = await eda.sch_SourcePrimitiveWire.remove({ ...id, primitiveId: 'da31ad4fb3194d4f' });
await eda.sch_SourceDocument.waitForPersistReady({ projectId }).catch(()=>{});
return r;
'''
(base/"rm_j4.js").write_text(js, encoding="utf-8")
print("ok")
