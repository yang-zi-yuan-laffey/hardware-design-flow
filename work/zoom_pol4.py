from PIL import Image
p = r"D:\大肥鱼工作区\circuit\fan-board\work\figs\moduleM1-breadboard.png"
im = Image.open(p)
im.crop((220,270,520,360)).resize((1200,360), Image.LANCZOS).save(r"D:\大肥鱼工作区\circuit\work\m1bb_c1_zoom.png")
im.crop((800,150,980,300)).resize((720,600), Image.LANCZOS).save(r"D:\大肥鱼工作区\circuit\work\m1bb_c2_zoom.png")
