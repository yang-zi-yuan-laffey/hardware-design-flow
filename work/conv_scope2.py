from PIL import Image
for n in ["PIC_5177","PIC_5178"]:
    p = rf"C:\Users\28065\Desktop\{n}.bmp"
    try:
        im = Image.open(p); print(n, im.size, im.mode)
        im.convert("RGB").save(rf"D:\大肥鱼工作区\circuit\work\{n}.png")
        print("saved")
    except Exception as e:
        print(n, "ERR", e)
