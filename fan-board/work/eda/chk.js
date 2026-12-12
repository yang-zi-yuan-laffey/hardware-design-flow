const p = await eda.dmt_Project.getCurrentProjectInfo();
const pages = await eda.dmt_Schematic.getAllSchematicPagesInfo();
return { project: p ? p.friendlyName : null, pages: (pages||[]).map(x => x.name) };