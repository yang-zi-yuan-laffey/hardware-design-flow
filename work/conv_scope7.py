from PIL import Image
for n in ["PIC_7004","PIC_7005","PIC_7006","PIC_7007"]:
    p = rf"C:\Users\28065\Desktop\{n}.bmp"
    try:
        im = Image.open(p)
        print(n, im.size, im.mode)
        im.convert("RGB").save(rf"D:\大肥鱼工作区\circuit\work\{n}.png")
        im.resize((im.width*3, im.height*3), Image.NEAREST).save(rf"D:\大肥鱼工作区\circuit\work\{n}_big.png")
    except Exception as e:
        print(n, "ERR", e)
