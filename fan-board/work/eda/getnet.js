const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0];
let r;
try { r = await eda.sch_Netlist.getNetlist({ projectId, schematicName: sch.name }); }
catch(e) { return { error: String(e && e.message || e), code: String(e && e.code || '') }; }
if (!r.ok) return { ok: false, err: r.error };
const v = r.value;
if (Array.isArray(v)) return { type: 'array', count: v.length, sample: v.slice(0,3) };
return { type: typeof v, keys: Object.keys(v||{}), sample: JSON.stringify(v).slice(0, 800) };