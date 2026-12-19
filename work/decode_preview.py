import json, base64, pathlib
j = json.loads(pathlib.Path(r"D:\大肥鱼工作区\circuit\work\eda\preview_resp.json").read_text(encoding="utf-8-sig"))
b64 = j["value"]["b64"]
out = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\figs\pcb-layout-preview.png")
out.write_bytes(base64.b64decode(b64))
from PIL import Image
im = Image.open(out); print(im.size)
