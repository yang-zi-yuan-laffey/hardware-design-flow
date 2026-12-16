from PIL import Image
p = r"D:\大肥鱼工作区\circuit\fan-board\work\figs\benchA-schematic.png"
im = Image.open(p); print(im.size)
im.crop((220,300,520,540)).resize((900,720), Image.LANCZOS).save(r"D:\大肥鱼工作区\circuit\work\benchA_c4_zoom.png")
im.crop((560,300,860,540)).resize((900,720), Image.LANCZOS).save(r"D:\大肥鱼工作区\circuit\work\benchA_c5_zoom.png")
