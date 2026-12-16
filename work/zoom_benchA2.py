from PIL import Image
p = r"D:\大肥鱼工作区\circuit\fan-board\work\figs\benchA-schematic.png"
im = Image.open(p)
im.crop((80,140,560,480)).resize((1200,850), Image.LANCZOS).save(r"D:\大肥鱼工作区\circuit\work\benchA_left_zoom.png")
