from PIL import Image
im = Image.open(r"D:\大肥鱼工作区\circuit\fan-board\work\figs\benchA-breadboard.png")
im.crop((300,190,620,330)).resize((1280,560)).save(r"D:\大肥鱼工作区\circuit\work\z_c4c7.png")
im.crop((640,190,900,330)).resize((1040,560)).save(r"D:\大肥鱼工作区\circuit\work\z_c5c8.png")
im.crop((150,420,260,520)).resize((550,500)).save(r"D:\大肥鱼工作区\circuit\work\z_c6.png")
