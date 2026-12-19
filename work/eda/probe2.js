const pcb = await eda.dmt_Pcb.getCurrentPcbInfo();
let comps = await eda.pcb_PrimitiveComponent.getAll();
return { pcb, n: comps && comps.length, sample: comps ? comps.slice(0,2) : null };
