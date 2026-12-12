const uuids = await eda.dmt_Project.getAllProjectsUuid();
const infos = [];
for (const u of (uuids||[])) {
  try { const i = await eda.dmt_Project.getProjectInfo(u); if (i) infos.push({ uuid: u, name: i.friendlyName }); } catch(e) {}
}
const cur = await eda.dmt_Project.getCurrentProjectInfo();
return { count: (uuids||[]).length, projects: infos, current: cur ? cur.friendlyName : null };