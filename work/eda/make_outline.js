// 12 x 15 mm 板框：x 0..472.44 mil, y 0..-590.55 mil（y 向下为负，与现有坐标一致）
const W = 12 * 39.3701, H = 15 * 39.3701;
const poly = eda.pcb_MathPolygon.createPolygon([0, 0, 'L', W, 0, 'L', W, -H, 'L', 0, -H, 'L', 0, 0]);
const line = await eda.pcb_PrimitivePolyline.create('', 11, poly, 6, false);
const lines = await eda.pcb_PrimitiveLine.getAll();
const pl = await eda.pcb_PrimitivePolyline.getAll ? await eda.pcb_PrimitivePolyline.getAll() : null;
return {W, H, ok: !!line, id: line && line.primitiveId, nPoly: pl ? pl.length : null};
