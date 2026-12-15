# skill-封装 · 素材包

> 目的：把「电路板设计流程」封装成 DSH skill 所需的所有素材集中在这里。
> 状态：**草稿**，基于 1 个真实项目（手机风扇调试板），**未安装**。

## 目录

```
skill-封装/
├─ SKILL.md.draft            对照这个改成 ~/.dsh/skills/<name>/SKILL.md 即可
├─ references/
│  ├─ 流程.md                面向用户的流程（五段 prose）
│  ├─ 流程-详细版.md          内部执行依据（门禁、自查、防跳步）
│  ├─ 审图清单.md             从两轮独立审查整理的可勾选项
│  ├─ 工具注意事项.md          ngspice / 立创EDA / 渲染 的踩坑
│  ├─ 错题本.md               E-001 ~ E-015
│  └─ 流程封装素材.md          错题→守卫映射、脚本清单、skill 结构草案
├─ templates/
│  ├─ state.yaml.example      阶段状态 + 清单
│  ├─ 台账.md                 坑 / 决定 / 变更
│  ├─ 错题本.md               空模板（原样）
│  └─ 搁置方案.md             SB 条目格式
└─ scripts/
   ├─ netcheck.py             网表反解比对
   ├─ pin_completeness.py     引脚完备性
   ├─ wire_overlap_check.py   线段重叠
   ├─ ngspice_runner.py / sim_cli.py   SPICE
   ├─ plot_sim_pil.py         仿真作图
   ├─ svgkit.py / bench_*.py  电路图/接线图
   └─ eda_*.js                立创EDA 驱动样例
```

## 怎么用

1. 等项目跑完、确认流程没问题了：
   - 把 `SKILL.md.draft` 改名为 `SKILL.md`
   - 整目录复制到 `~/.dsh/skills/circuit-design-flow/`
2. **不要现在装**——还没验证，等第二个项目跑完再说（见 `references/流程封装素材.md` 第七节）
3. 改的时候优先动 `SKILL.md`（规则层面），`references/` 是细节，`scripts/` 是工具

## 哪些是通用的、哪些是项目特有的

| 通用（可进 skill） | 项目特有（不能直接搬） |
|---|---|
| 五阶段划分、门禁规则 | 风扇板的需求、接口、网表 |
| 审图检查项 | 具体器件型号、引脚号 |
| 网表/重叠/完备性检查方法 | 那份 `state.yaml` 的内容 |
| 立创 CLI 驱动套路 | 具体的 JS 脚本数据 |
| 仿真/作图工具链 | 具体温度、电压数值 |

## 注意

- 脚本里的路径硬编码了 `D:\大肥鱼工作区\circuit`，通用化要改成相对路径/参数
- `eda_*.js` 是针对 Schematic3 的，换项目要改
- 比赛需要 3 个可运行案例，这个包里目前只有第 1 个的素材
