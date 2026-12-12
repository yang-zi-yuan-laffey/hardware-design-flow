import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\tools\plot_sim_pil.py")
s = p.read_text(encoding="utf-8")
s = s.replace('''            self.d.text((self.l - 14, (self.t + self.b) // 2), ylabel,
                        fill=FG, font=self.f_lab, anchor="rm")''',
'''            self.d.text((12, (self.t + self.b) // 2), ylabel,
                        fill=FG, font=self.f_lab, anchor="lm")''')
p.write_text(s, encoding="utf-8")
print("ok")
