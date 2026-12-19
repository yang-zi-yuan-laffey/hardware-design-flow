import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\work\pack_layout.py")
s = p.read_text(encoding="utf-8")
s = s.replace("    for _,a in placed:\n        if b[0] < a[2]+gap and a[0] < b[2]+gap and b[1] < a[3]+gap and a[1] < b[3]+gap:\n            return True",
              "    for e in placed:\n        a = e[1:]\n        if b[0] < a[2]+gap and a[0] < b[2]+gap and b[1] < a[3]+gap and a[1] < b[3]+gap:\n            return True")
p.write_text(s, encoding="utf-8")
