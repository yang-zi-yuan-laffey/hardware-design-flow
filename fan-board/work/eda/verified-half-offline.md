# 半离线模式验证（2026-12-12）

## 结论：全部通过

| 步 | 结果 |
|---|---|
| mode query | HALF_OFFLINE ✅ |
| open --headless | 696 ms 建会话 ✅ |
| getProjectsPaths | 可用（在线模式时被禁）✅ |
| createProject(fileFormat=eprj3) | 生成本地文件夹工程 ✅ |
| createSchematic | 自动带图页 P1 ✅ |
| add 器件 | R1 放置成功 ✅ |
| add 导线 + 网络标签 | 成功，网络名写入 ✅ |
| 落盘 | P1.esch2 从 78 KB 增到 107 KB ✅ |

## `.eprj3` 结构（实测）

```
fanboard_test_xxx/
├─ xxx.eprj3              # 工程索引（JSON）
├─ eprj3-intro.md         # 官方格式说明（工程自带）
├─ sch/Schematic1/
│   ├─ P1.esch2           # 原理图源，JSON 记录流
│   └─ Schematic1.ecfg    # 设计规则
├─ pcb/PCB1.epcb2
└─ panel/Panel1.epan2
```

## `.esch2` 记录格式（实测）

每行一条：`{"type":"...","ticket":N,"id":"..."}||{...字段...}|`

实测出现的类型：DOCHEAD / META / COMPONENT / ATTR / WIRE / LINE / PIN / PAD / PART / LAYER / POLY / FILL / RECT / TABLE / OBJ / BLOB / CANVAS / ACTIVE_LAYER / ELE_PLACEHOLDER

关键观察：
- 器件放置会自动把符号/封装复制进工程（P1.esch2 从 78 KB 涨到 107 KB 只是加了一个电阻 + 两条线）
- 网络标签以 `ATTR` 记录存储（key=NET，parentId 指向导线组）
- 导线由 `WIRE`（组）+ `LINE`（线段）两级组成

## 坐标单位

R1 放在 (100,100)，两引脚在 (80,100)/(120,100) → 40 单位间距。

## 注意事项

- `createSchematic` 在 `eda.dmt_Schematic` 上，不在 `dmt_Project`
- 引脚连接必须让导线端点与引脚坐标**完全一致**，接口不做吸附
- 只有水平和垂直线段，斜线会被拒（WIRE_GEOMETRY_INVALID）