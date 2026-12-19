import pathlib
print(pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\hw\pcb\PCB1.epcb2").read_text(encoding="utf-8",errors="replace")[:600])
