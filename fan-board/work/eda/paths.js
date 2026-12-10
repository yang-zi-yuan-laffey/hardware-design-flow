const paths = await eda.sys_FileSystem.getProjectsPaths();
const edaPath = await eda.sys_FileSystem.getEdaPath();
const libs = await eda.sys_FileSystem.getLibrariesPaths();
return { projects: paths, edaPath: edaPath, libraries: libs };