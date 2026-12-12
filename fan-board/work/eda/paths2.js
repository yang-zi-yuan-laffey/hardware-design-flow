const paths = await eda.sys_FileSystem.getProjectsPaths();
const edaPath = await eda.sys_FileSystem.getEdaPath();
return { projects: paths, edaPath: edaPath };