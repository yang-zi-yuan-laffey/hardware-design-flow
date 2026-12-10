return {
  version: eda.sys_Environment.getEditorCurrentVersion(),
  isClient: eda.sys_Environment.isClient(),
  hasDmtProject: typeof eda.dmt_Project !== 'undefined'
};