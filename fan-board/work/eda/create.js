const name = 'fanboard_test_' + Date.now();
const uuid = await eda.dmt_Project.createProject(name, undefined, undefined, undefined, '风扇调试板测试工程', undefined, 'eprj3');
if (!uuid) return { error: 'createProject returned undefined' };
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w' + Math.random(), 2000, r));
const info = await eda.dmt_Project.getProjectInfo(uuid);
return { uuid, info: info ? JSON.parse(JSON.stringify(info)) : null };