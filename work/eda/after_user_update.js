const pcbs = await eda.dmt_Pcb.getAllPcbsInfo();
const comps = await eda.pcb_PrimitiveComponent.getAll();
const rows = comps.map(c => ({d:c.designator, fp: c.otherProperty && c.otherProperty['Footprint'], sf: c.otherProperty && c.otherProperty['Supplier Footprint'], v: c.otherProperty && c.otherProperty['Value'], fpUuid: c.footprint && c.footprint.uuid}));
const pick = rows.filter(r => ['C6','C9','C10','C11','C1'].includes(r.d)).sort((a,b)=>a.d<b.d?-1:1);
return {pcbs: pcbs.map(p=>({u:p.uuid,n:p.name})), n: comps.length, pick};
