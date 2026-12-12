const uuid = await eda.dmt_Project.createProject('fan_board', 'fanboard', undefined, undefined, '手机风扇调试板', undefined, 'eprj3');
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 2500, r));
return { uuid };