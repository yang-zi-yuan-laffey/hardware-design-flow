from PIL import Image
for n in ["PIC_4142"]:
    im = Image.open(rf"C:\Users\28065\Desktop\{n}.bmp"); print(im.size, im.mode)
    im.convert("RGB").save(rf"D:\大肥鱼工作区\circuit\work\{n}.png")
    im.resize((im.width*3, im.height*3), Image.NEAREST).save(rf"D:\大肥鱼工作区\circuit\work\{n}_big.png")
