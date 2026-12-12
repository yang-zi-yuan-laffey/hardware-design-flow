import sys
sys.path.insert(0, r"D:\大肥鱼工作区\circuit\tools")
from ngspice_runner import Ngspice
ng = Ngspice()
print(ng.version())
