import pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board")
root = base.parent

# 1. state.yaml：删掉 10uF 那条过时 open question
p = base/"state.yaml"; s = p.read_text(encoding="utf-8")
s = s.replace("  - 风扇为带驱动 IC 的无刷类型，需 10uF 滤波 + PWM>=20kHz\n", "  - C9 取 100nF（10µF 会抹平 PWM），PWM 兼容性待实测（见 SB-18）\n")
p.write_text(s, encoding="utf-8")

# 2. 接口：关联 BOM 版本
p = base/"接口.md"; s = p.read_text(encoding="utf-8")
s = s.replace("- 关联：需求 v1.1、BOM v1.1", "- 关联：需求 v1.2、BOM v2.0")
p.write_text(s, encoding="utf-8")

# 3. 手机端：对应接口版本
p = base/"手机端接口说明.md"; s = p.read_text(encoding="utf-8")
s = s.replace("- 对应板卡接口：v1.3", "- 对应板卡接口：v1.5")
p.write_text(s, encoding="utf-8")

# 4. 搁置方案：SB-01 路径与前提更新 + 新增 SB-19
p = base/"搁置方案.md"; s = p.read_text(encoding="utf-8")
s = s.replace("- **相关文件**：`hw/sch/Schematic2/P1.esch2`、`work/eda/`",
              "- **相关文件**：`hw/sch/Schematic3/P1.esch2`、`work/eda/`\n- **补充（2026-12-12）**：连通性检查器已写出（`work/netcheck6.py`），可反解网表逐网比对，B 方案的技术前提已具备")
add = """
### SB-19 · 连接器改焊盘 / 1.25 mm（板框冲突）

- **是什么**：J1–J4 目前用 XH2.54 直插，4 只 footprint 约 240–250 mm²，而 12×15 mm 板框只有 180 mm²
- **为什么搁置**：原理图上连接器只提供网络接点，换封装不影响电气；等 PCB 阶段按实际空间定
- **捡回来的条件**：进入 PCB 布局前必须解决，否则 FR-006 不成立
- **三种解法**：
  1. 改**焊盘**（最省空间，直接焊漆包线）— 推荐
  2. 改 **1.25 mm 卧贴座**（可插拔，但占高）
  3. 放宽板框（需用户确认手机内部是否有空间）
- **注意**：J4 的第 1 脚已断开（见 SB-20），实际只剩 4 个信号脚
"""
s = s.replace("## 使用说明", add.strip() + "\n\n## 使用说明")
p.write_text(s, encoding="utf-8")

# 5. 器件编号对照：同步 D1/C9/连接器
p = base/"work/器件编号对照.md"; s = p.read_text(encoding="utf-8")
s = s.replace("| D1 | BAT54 (30V/200mA) | C2931736 | SOT-23 | 扩展 |",
              "| D1 | B5819W (40V/1A) | C2943878 | SOD-123 | 扩展 |")
s = s.replace("| C2,C9 | 10µF 10V | C15850 | 0805 | 基础 |",
              "| C2 | 10µF 25V | C15850 | 0805 | 基础 |\n| C9 | 100nF | C14663 | 0603 | 基础 |")
s = s.replace("统计：基础库 7 个料号，扩展库 10 个料号。",
              "| J1,J2 | XH2.54-2P | C9900004348 | XH2.54-2P | 扩展 |\n| J3 | 3P_2.54MM_WOTIE | C9900004258 | XH2.54-3P | 扩展 |\n| J4 | XH2.54-5P | C9900017328 | XH2.54-5P | 扩展 |\n\n统计：33 件、19 个料号（2026-12-12 更新）。")
p.write_text(s, encoding="utf-8")

# 6. 错题本 E-012：文档不同步
p = root/"错题本.md"; s = p.read_text(encoding="utf-8")
s += """
## E-012 · 改设计后只更新了一处文档

- **错在哪**：改 D1/C9/补连接器后，只更新了 BOM 和网表，`器件编号对照.md`、`state.yaml`、`实际网表.md`、版本引用全都没跟上，独立审查一次抓出 6 处
- **为什么犯**：把"主文档"当成了唯一真相，忽略了派生文档（对照表、状态文件、快照）
- **怎么防**：变更时列一张"受影响文档清单"，逐一勾选；派生文档优先用脚本重新生成，不手改
"""
p.write_text(s, encoding="utf-8")
print("docs synced")
