const p = await eda.dmt_Project.getCurrentProjectInfo();
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
return {
  project: p ? { uuid: p.uuid, name: p.friendlyName } : null,
  schematicCount: schs ? schs.length : 0,
  schematics: schs ? schs.map(s => ({ name: s.name, pages: (s.page || []).length })) : []
};