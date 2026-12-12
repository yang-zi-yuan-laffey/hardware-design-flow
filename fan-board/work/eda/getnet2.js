const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0];
const r = await eda.sch_Netlist.getNetlist({ projectId, schematicName: sch.name, type: 'JLCEDA' });
if (!r.ok) return { ok: false, err: r.error };
const v = r.value;
return { ok: true, kind: Array.isArray(v) ? 'array' : typeof v,
         count: Array.isArray(v) ? v.length : (v && v.length),
         text: (typeof v === 'string' ? v : JSON.stringify(v)).slice(0, 1200) };