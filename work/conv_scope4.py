from PIL import Image
for n in ["PIC_9182","PIC_9183","PIC_9184"]:
    p = rf"C:\Users\28065\Desktop\{n}.bmp"
    im = Image.open(p); print(n, im.size, im.mode)
    im.convert("RGB").save(rf"D:\大肥鱼工作区\circuit\work\{n}.png")
    im.resize((im.width*3, im.height*3), Image.NEAREST).save(rf"D:\大肥鱼工作区\circuit\work\{n}_big.png")
    im.crop((0,0,320,30)).resize((1280,120), Image.NEAREST).save(rf"D:\大肥鱼工作区\circuit\work\{n}_top.png")
    im.crop((0,190,320,240)).resize((1280,200), Image.NEAREST).save(rf"D:\大肥鱼工作区\circuit\work\{n}_bot.png")
