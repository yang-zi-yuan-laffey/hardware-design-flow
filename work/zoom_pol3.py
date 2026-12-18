from PIL import Image
p = r"D:\大肥鱼工作区\circuit\fan-board\work\figs\moduleM1-breadboard.png"
im = Image.open(p)
im.crop((220,270,520,360)).resize((1200,360), Image.LANCZOS).save(r"D:\大肥鱼工作区\circuit\work\m1bb_c1_zoom.png")
im.crop((800,150,980,300)).resize((720,600), Image.LANCZOS).save(r"D:\大肥鱼工作区\circuit\work\m1bb_c2_zoom.png")
p2 = r"D:\大肥鱼工作区\circuit\fan-board\work\figs\benchA-breadboard.png"
im2 = Image.open(p2)
im2.crop((640,190,900,330)).resize((1040,560), Image.LANCZOS).save(r"D:\大肥鱼工作区\circuit\work\m2bb_c5_zoom2.png")
