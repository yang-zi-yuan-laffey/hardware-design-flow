from PIL import Image
im = Image.open(r"D:\大肥鱼工作区\circuit\fan-board\work\figs\moduleM3-breadboard.png")
im.crop((110,180,700,380)).resize((1180,400)).save(r"D:\大肥鱼工作区\circuit\work\pd_left.png")
im2 = Image.open(r"D:\大肥鱼工作区\circuit\fan-board\work\figs\benchA-breadboard.png")
im2.crop((240,190,600,340)).resize((1080,450)).save(r"D:\大肥鱼工作区\circuit\work\pd_m2.png")
