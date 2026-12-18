from PIL import Image
im = Image.open(r"D:\大肥鱼工作区\circuit\fan-board\work\figs\moduleM1-breadboard.png")
im.crop((800,150,980,330)).resize((720,720), Image.LANCZOS).save(r"D:\大肥鱼工作区\circuit\work\m1bb_c2_zoom.png")
