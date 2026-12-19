const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const comps = await eda.pcb_PrimitiveComponent.get(ids);
const rows = comps.map(c => ({ d: c.designator, fp: (c.otherProperty && (c.otherProperty.Footprint || c.otherProperty["Supplier Footprint"])) || "", sid: c.supplierId || "" }));
return { n: rows.length, rows };
