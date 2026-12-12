const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0]; const page = sch.page[0];
const out = { schName: sch.name, pageName: page.name };
try {
  const pinfo = await eda.dmt_Schematic.getSchematicPageInfo(page.name);
  out.pageInfo = pinfo === undefined ? 'undefined' : JSON.parse(JSON.stringify(pinfo));
} catch (e) { out.pageErr = String(e && e.message || e); }
try {
  const r = await eda.sch_SourcePin.getGeometry({ projectId, schematicName: sch.name, pageName: page.name, designator: 'U1' });
  out.geom = r.ok ? JSON.parse(JSON.stringify(r.value)).slice(0, 500) : JSON.parse(JSON.stringify(r.error));
} catch (e) { out.geomErr = String(e && e.message || e); }
return out;