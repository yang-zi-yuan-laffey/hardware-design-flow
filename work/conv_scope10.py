from PIL import Image
for n in ["PIC_9079","PIC_9080","PIC_9081"]:
    p = rf"C:\Users\28065\Desktop\{n}.bmp"
    im = Image.open(p); print(n, im.size, im.mode)
    im.convert("RGB").save(rf"D:\大肥鱼工作区\circuit\work\{n}.png")
    im.resize((im.width*3, im.height*3), Image.NEAREST).save(rf"D:\大肥鱼工作区\circuit\work\{n}_big.png")
