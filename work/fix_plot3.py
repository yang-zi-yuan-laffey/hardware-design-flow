import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\tools\plot_sim_pil.py")
s = p.read_text(encoding="utf-8")
# 图3 刻度与轴标题错开
s = s.replace('''        p.d.text((cx, p.b + 26), lab, fill=FG, font=p.f_tick, anchor="mt")''',
              '''        p.d.text((cx, p.b + 8), lab, fill=FG, font=p.f_tick, anchor="mt")''')
# 勾选符号改成箭头，避免缺字形
s = s.replace('"✓ 选定 0.006"', '"→ 选定 0.006"')
# 图例说明下移，避开柱子数值
s = s.replace('''    p.text(p.l + 14, p.t + 44, "蓝=命令信号最长连击    橙/红=音乐最坏连击（≥12 会误触发）", (90, 90, 90), 14)''',
              '''    p.text(p.l + 14, p.b - 18, "蓝=命令信号最长连击    橙/红=音乐最坏连击（≥12 会误触发）", (90, 90, 90), 14)''')
p.write_text(s, encoding="utf-8")
print("ok")
