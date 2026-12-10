# 立创 EDA CLI 验证记录（2026-12-10）

## 环境
- 客户端 4.1.126（≥ CLI 要求的 4.1.70）
- 模式：ONLINE（不能切半离线，见下）

## 已验证的链路
1. `open --path <本地工程.eprj2> --headless true` → 拿到 sessionId
2. `invoke --session <id> --code-file x.js` → 在编辑器里执行 JS
3. `eda.dmt_Project.getCurrentProjectInfo()` → 工程 UUID
4. `eda.dmt_Schematic.getAllSchematicsInfo()` → 原理图/图页
5. `eda.lib_Device.searchByProperties({supplierId:'C25804'})` → 按立创编号查器件
6. `eda.sch_SourcePrimitiveComponent.add({...})` → 放置器件
7. `eda.sch_SourcePrimitiveComponent.get({designator:'R1'})` → 回读
8. 落盘：.eprj2 文件从 540672 → 544768 字节

## 关键参数
- 系统库 UUID：`0819f05c4eef4c71ace90d822a990e87`（add 时必填）
- 器件用 `supplierId`（C 编号）精确查，模糊搜索返回结果不可用
- 坐标单位：R1 放在 (100,100)，两个引脚在 (80,100)/(120,100)

## 限制
- ONLINE 模式下 `SYS_FileSystem.getProjectsPaths` 被禁（"非半、全离线客户端环境无法调用"）
- `mode switch` 从 ONLINE 切不出去（官方明确 online is fixed）
- `batchSearchDevices` 服务端返回结构异常，改用 `searchByProperties`

## PowerShell 注意事项
- 不能直接捕获该程序的 stdout，必须 `Start-Process -RedirectStandardOutput`