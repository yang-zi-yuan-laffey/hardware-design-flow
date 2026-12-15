import pathlib
for pth in [r"D:\大肥鱼工作区\circuit\references\工具注意事项.md",
            r"C:\Users\28065\.dsh\skills\hardware-design-flow\references\工具注意事项.md"]:
    q = pathlib.Path(pth); t = q.read_text(encoding="utf-8")
    if "探头衰减" not in t:
        t = t.rstrip() + """

## 示波器

- **探头档位（1×/10×）和示波器内的衰减设置必须一致**：探头 1× 而示波器设 10× 时，读数是实际值的 10 倍（反向则 1/10）
- 测电源纹波：AC 耦合 + 20 MHz 带宽限制 + 地线尽量短；时基按纹波频率选（MHz 级开关纹波用 1–2 µs/div）
- 1 kHz 量级的大波形是风扇换相/负载脉冲，不是升压开关纹波，别混为一谈
"""
        q.write_text(t, encoding="utf-8")
        print("已加示波器注意:", pth)
