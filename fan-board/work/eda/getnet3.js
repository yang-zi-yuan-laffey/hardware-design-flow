const txt = await eda.sch_Netlist.getNetlist('Protel2');
return { len: (txt||'').length, head: (txt||'').slice(0, 600) };