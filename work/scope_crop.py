from PIL import Image
for n in ["PIC_5177","PIC_5178"]:
    im = Image.open(rf"C:\Users\28065\Desktop\{n}.bmp").convert("RGB")
    im.resize((960,720), Image.NEAREST).save(rf"D:\大肥鱼工作区\circuit\work\{n}_big.png")
    im.crop((0,0,320,30)).resize((1280,120), Image.NEAREST).save(rf"D:\大肥鱼工作区\circuit\work\{n}_top.png")
    im.crop((0,190,320,240)).resize((1280,200), Image.NEAREST).save(rf"D:\大肥鱼工作区\circuit\work\{n}_bot.png")
print("done")
