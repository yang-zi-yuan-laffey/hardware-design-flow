import pathlib
root = pathlib.Path(r"D:\大肥鱼工作区\circuit")
base = root/"fan-board"

# 1) state.yaml 增加阶段清单
p = base/"state.yaml"; s = p.read_text(encoding="utf-8")
checklist = """
stage_checklist:
  # 规则：未完成项 >= 1 时，禁止建议进入下一阶段
  stage3:
    "3.1 接口冻结": done
    "3.2 软件在环": done
    "3.3 原理图": wip        # 图完成，ERC 未跑
    "3.3 ERC 电气规则检查": todo
    "3.4 仿真": todo          # 音频前端 + 升压外围
    "3.5 面包板": todo        # 用户搭建，含 SB-18 PWM 兼容实测
  stage4:
    "4.1 布局规划": todo
    "4.2 布局": todo
    "4.3 布线": todo
    "4.4 DRC + 自查": todo
    "4.5 生产包": todo
"""
s = s.replace("next_action:", checklist.strip() + "\n\nnext_action:")
p.write_text(s, encoding="utf-8")

# 2) 流程-详细版 增加硬规则
p = root/"流程-详细版.md"; s = p.read_text(encoding="utf-8")
rule = """
## 防跳步规则（硬性）

**任何"下一步做什么"的建议，必须先输出当前阶段的清单勾选状态。**

格式固定：

```
阶段三清单：3.1 ✅  3.2 ✅  3.3 ⚠️(ERC未跑)  3.4 ❌  3.5 ❌
未完成：3.3-ERC、3.4、3.5 —— 不能进入阶段四
```

规则：
1. 未完成项 ≥ 1 时，**禁止**说"下一步进 PCB/下一阶段"
2. 清单以 `state.yaml` 的 `stage_checklist` 为准，不许凭记忆
3. 用户主动要求跳步时，必须先列出缺什么、缺的后果，再由用户决定
4. 每次阶段推进前重新核对一遍，防止中途漏项

## 明确不做的事
"""
s = s.replace("## 明确不做的事", rule.rstrip())
p.write_text(s, encoding="utf-8")

# 3) 错题本
p = root/"错题本.md"; s = p.read_text(encoding="utf-8")
s += """
## E-013 · 跳阶段（最严重的一类）

- **错在哪**：第三阶段只走完"接口冻结 / 软件在环 / 原理图"，就直接问"连接器怎么定、定了进 PCB"，把 3.4 仿真和 3.5 面包板整个跳过了
- **为什么犯**：把"原理图做完"当成了"设计阶段做完"；注意力被眼前的连接器尺寸问题带走，没有回头核对阶段清单
- **怎么防**：三层机制——①`state.yaml` 里维护 `stage_checklist`；②流程规范规定"提议下一步前必须先打印清单勾选状态"；③未完成项 ≥1 时禁止提"进入下一阶段"
- **后果**：如果真按当时的思路走，等于没仿真、没面包板就投板，前两轮审查白做
"""
p.write_text(s, encoding="utf-8")
print("三层机制已写入")
