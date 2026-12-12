import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\tools\plot_sim_pil.py")
s = p.read_text(encoding="utf-8")

# 1) 纵轴标签改为横向画在绘图区左上角外侧，不再旋转贴图
old_axis = '''        if ylabel:
            tmp = Image.new("RGB", (260, 34), BG)
            ImageDraw.Draw(tmp).text((130, 17), ylabel, fill=FG, font=self.f_lab, anchor="mm")
            self.img.paste(tmp.rotate(90, expand=True), (14, (t + b) // 2 - 130))'''
new_axis = '''        if ylabel:
            self.d.text((self.l - 92, (self.t + self.b) // 2), ylabel,
                        fill=FG, font=self.f_lab, anchor="mm")'''
assert old_axis in s
s = s.replace(old_axis, new_axis)

# 2) 1–6k 命令标记：不再逐个写底部标签，改成标题下的一行图例
old_bot = '''        p.dot(f, g, RED)
        p.text(p.x(f), p.b + 26, name, RED, 12, "mt")
        p.text(p.x(f), p.b + 44, f"{f/1000:g}k", RED, 12, "mt")
        p.text(p.x(f), p.y(g) - 14, f"{g:.3f}", RED, 13, "mb")'''
new_bot = '''        p.dot(f, g, RED)
        p.text(p.x(f), p.y(g) - 16, f"{g:.3f}", RED, 13, "mb")'''
assert old_bot in s
s = s.replace(old_bot, new_bot)

# 3) 图1 增加一行图例说明
old_hdr = '''    p.text(p.l + 14, p.t + 18, "黄色带 = 1–6 kHz 命令频段", (140, 110, 0), 15)
    p.text(p.l + 14, p.t + 42, "全带增益 0.19–0.21，起伏仅 0.76 dB", (140, 110, 0), 15)'''
new_hdr = '''    p.text(W // 2, 90,
           "1k STOP   2k LOW   3k HIGH   4k TIMER30   5k RESET   6k HEARTBEAT",
           RED, 16, "mm")
    p.text(p.l + 14, p.t + 18, "黄色带 = 1–6 kHz 命令频段", (140, 110, 0), 15)
    p.text(p.l + 14, p.t + 42, "全带增益 0.19–0.21，起伏仅 0.76 dB", (140, 110, 0), 15)'''
assert old_hdr in s
s = s.replace(old_hdr, new_hdr)
p.write_text(s, encoding="utf-8")
print("已修正排版")
