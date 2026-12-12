const pinfo = await eda.dmt_Schematic.getAllSchematicPagesInfo();
return (pinfo||[]).map(p => ({ name: p.name, paper: p.paper || p.pageSize || null }));