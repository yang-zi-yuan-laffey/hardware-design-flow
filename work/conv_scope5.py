from PIL import Image
p = r"C:\Users\28065\Desktop\PIC_197.bmp"
im = Image.open(p); print(im.size, im.mode)
im.convert("RGB").save(r"D:\大肥鱼工作区\circuit\work\PIC_197.png")
im.resize((im.width*3, im.height*3), Image.NEAREST).save(r"D:\大肥鱼工作区\circuit\work\PIC_197_big.png")
im.crop((0,0,320,30)).resize((1280,120), Image.NEAREST).save(r"D:\大肥鱼工作区\circuit\work\PIC_197_top.png")
im.crop((0,190,320,240)).resize((1280,200), Image.NEAREST).save(r"D:\大肥鱼工作区\circuit\work\PIC_197_bot.png")
