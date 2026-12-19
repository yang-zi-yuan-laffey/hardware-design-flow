const a = await eda.pcb_PrimitiveAttribute.getAll();
let n = 0;
for (const x of a) {
  if (x.key === 'Designator' && x.valueVisible) {
    try { const r = await eda.pcb_PrimitiveAttribute.modify(x.primitiveId, { valueVisible: false }); if (r) n++; } catch(e) {}
  }
}
return { total: a.length, hidden: n };
