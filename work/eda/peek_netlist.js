try {
  const n = await eda.sch_Netlist.getNetlist();
  if (!n) return 'null netlist';
  const s = typeof n === 'string' ? n : JSON.stringify(n);
  return {len: s.length, hasC10: s.includes('C10'), hasC9: s.includes('C9'), snippet: s.slice(0, 600)};
} catch(e) { return 'ERR ' + String(e).slice(0,200); }
