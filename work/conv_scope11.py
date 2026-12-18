from PIL import Image
p = r"C:\Users\28065\Desktop\PIC_2207.bmp"
im = Image.open(p); print(im.size, im.mode)
im.convert("RGB").save(r"D:\大肥鱼工作区\circuit\work\PIC_2207.png")
im.resize((im.width*3, im.height*3), Image.NEAREST).save(r"D:\大肥鱼工作区\circuit\work\PIC_2207_big.png")
