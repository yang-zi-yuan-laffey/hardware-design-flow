import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\tools\plot_sim_pil.py")
s = p.read_text(encoding="utf-8")
s = s.replace('''            self.d.text((self.l - 92, (self.t + self.b) // 2), ylabel,
                        fill=FG, font=self.f_lab, anchor="mm")''',
'''            self.d.text((self.l - 14, (self.t + self.b) // 2), ylabel,
                        fill=FG, font=self.f_lab, anchor="rm")''')
# 60mv 标签移到线旁
s = s.replace('''    q.text(q.x(0.05), q.y(108), "±100 mV 旧门限", RED, 13)
    q.text(q.x(0.05), q.y(-108), "±60 mV 新门限", PURPLE, 13)''',
'''    q.text(q.x(0.05), q.y(108), "±100 mV 旧门限", RED, 13)
    q.text(q.x(0.05), q.y(72), "±60 mV 新门限", PURPLE, 13)''')
p.write_text(s, encoding="utf-8")
print("ok")
