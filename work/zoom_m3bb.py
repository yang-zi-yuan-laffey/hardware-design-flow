from PIL import Image
im = Image.open(r"D:\大肥鱼工作区\circuit\fan-board\work\figs\moduleM3-breadboard.png")
print(im.size)
im.crop((110,150,640,380)).resize((1272,552)).save(r"D:\大肥鱼工作区\circuit\work\m3bb_left.png")
im.crop((640,150,1100,380)).resize((1150,575)).save(r"D:\大肥鱼工作区\circuit\work\m3bb_right.png")
im.crop((250,340,640,560)).resize((1170,660)).save(r"D:\大肥鱼工作区\circuit\work\m3bb_555.png")
