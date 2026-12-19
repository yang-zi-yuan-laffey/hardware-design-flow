const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const id = { projectId, schematicName: sch.name, pageName: page.name };
const out = {};
for (const d of ['C6','C10','C11','C1']) {
  const g = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: d });
  out[d] = g.ok ? {name: g.value.name || (g.value.properties && g.value.properties['Manufacturer Part']), p: g.value.properties && {fp: g.value.properties['Footprint'], sfp: g.value.properties['Supplier Footprint'], sid: g.value.properties['Supplier Part'], val: g.value.properties['Value'], mpn: g.value.properties['Manufacturer Part'], sm: g.value.properties['Symbol']}} : 'err';
}
return out;
