from PIL import Image
for n in ["PIC_4517","PIC_4518"]:
    p = rf"C:\Users\28065\Desktop\{n}.bmp"
    im = Image.open(p); print(n, im.size, im.mode)
    im.convert("RGB").save(rf"D:\大肥鱼工作区\circuit\work\{n}.png")
    im.resize((im.width*3, im.height*3), Image.NEAREST).save(rf"D:\大肥鱼工作区\circuit\work\{n}_big.png")
