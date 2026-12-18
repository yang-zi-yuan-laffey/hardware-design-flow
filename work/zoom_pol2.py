from PIL import Image
p = r"D:\大肥鱼工作区\circuit\fan-board\work\figs\benchA-breadboard.png"
im = Image.open(p)
print(im.size)
im.crop((300,190,620,330)).resize((1280,560), Image.LANCZOS).save(r"D:\大肥鱼工作区\circuit\work\m2bb_c4_c7_zoom.png")
im.crop((640,190,900,330)).resize((1040,560), Image.LANCZOS).save(r"D:\大肥鱼工作区\circuit\work\m2bb_c5_c8_zoom.png")
im.crop((150,420,260,520)).resize((550,500), Image.LANCZOS).save(r"D:\大肥鱼工作区\circuit\work\m2bb_c6_zoom.png")
