"""ngspice 驱动：直接调用 KiCad 自带的 ngspice.dll（ngspice-46）。

为什么不用独立安装的 ngspice：
    KiCad 10.0.8 的 bin/ngspice.dll 就是完整的 libngspice，导出 C API，
    可用 ctypes 无头驱动，省去 20 MB 下载与安装。

已知约束（重要）：
    ngspice 在 Windows 下按 ANSI(GBK) 解析路径，含中文的路径会失败。
    因此所有仿真都先复制到 ASCII 暂存目录 %LOCALAPPDATA%\\dsh-sim\\ 运行，
    结果再复制回项目目录。
"""

from __future__ import annotations

import ctypes
import os
import shutil
import uuid
from pathlib import Path

KICAD_BIN = Path(r"D:\Program Files\KiCad\10.0\bin")
SCRATCH = Path(os.environ.get("LOCALAPPDATA", r"C:\Temp")) / "dsh-sim"

_SENDCHAR = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_void_p)
_SENDSTAT = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_void_p)
_CTRL = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_bool, ctypes.c_int, ctypes.c_bool, ctypes.c_int, ctypes.c_void_p)
_SENDDATA = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_void_p, ctypes.c_int)
_SENDINIT = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p)
_BG = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_bool, ctypes.c_int, ctypes.c_void_p)


class Ngspice:
    """单例式封装：加载 DLL、注册回调、执行命令、导出数据。"""

    def __init__(self, bindir: Path = KICAD_BIN):
        dll = bindir / "ngspice.dll"
        if not dll.exists():
            raise FileNotFoundError(f"找不到 ngspice.dll：{dll}")
        try:
            os.add_dll_directory(str(bindir))
        except (AttributeError, OSError):
            pass
        self.lib = ctypes.CDLL(str(dll))
        self.log: list[str] = []

        @_SENDCHAR
        def cb_char(s, ident, ud):
            self.log.append(s.decode(errors="replace"))
            return 0

        @_SENDSTAT
        def cb_stat(s, ident, ud):
            return 0

        @_CTRL
        def cb_exit(quit_, status, unload, ident, ud):
            return 0

        @_SENDDATA
        def cb_data(vec, ident, n, vals, flags):
            return 0

        @_SENDINIT
        def cb_init(vec, ident, ud):
            return 0

        @_BG
        def cb_bg(running, ident, ud):
            return 0

        # 必须保持引用，否则回调被 GC 后崩溃
        self._callbacks = (cb_char, cb_stat, cb_exit, cb_data, cb_init, cb_bg)

        self.lib.ngSpice_Init.argtypes = [_SENDCHAR, _SENDSTAT, _CTRL, _SENDDATA, _SENDINIT, _BG, ctypes.c_void_p]
        self.lib.ngSpice_Init.restype = ctypes.c_int
        self.lib.ngSpice_Command.argtypes = [ctypes.c_char_p]
        self.lib.ngSpice_Command.restype = ctypes.c_int

        rc = self.lib.ngSpice_Init(*self._callbacks, None)
        if rc != 0:
            raise RuntimeError(f"ngSpice_Init 失败，返回 {rc}")
        self.command("set filetype=ascii")
        self.scratch_ready = False

    # ---------- 基础操作 ----------

    def command(self, cmd: str) -> int:
        return self.lib.ngSpice_Command(cmd.encode("ascii", errors="strict"))

    def version(self) -> str:
        self.log.clear()
        self.command("version")
        for line in self.log:
            if "ngspice-" in line:
                return line.strip()
        return "unknown"

    def _prepare_scratch(self) -> Path:
        if not self.scratch_ready:
            SCRATCH.mkdir(parents=True, exist_ok=True)
            self.scratch_ready = True
            self.command(f"cd {SCRATCH.as_posix().replace(' ', chr(92) + ' ')}")
        return SCRATCH

    # ---------- 仿真 ----------

    def run_netlist(self, netlist: str, vectors: list[str], tag: str = "") -> dict[str, list[tuple[float, float]]]:
        """执行一份网表，返回 {向量名: [(x, y), ...]}。

        netlist 末尾必须包含分析语句（.dc/.tran/.ac 等）。
        """
        scratch = self._prepare_scratch()
        run_id = f"{tag or 'sim'}_{uuid.uuid4().hex[:8]}"
        cir = scratch / f"{run_id}.cir"
        clean = netlist.encode("ascii", "ignore").decode("ascii")
        cir.write_text(clean, encoding="ascii")

        self.log.clear()
        if self.command(f"source {cir.as_posix()}") != 0:
            raise RuntimeError("source 失败：" + "\n".join(self.log[-12:]))
        if self.command("run") != 0:
            raise RuntimeError("run 失败：" + "\n".join(self.log[-12:]))

        result: dict[str, list[tuple[float, float]]] = {}
        for vec in vectors:
            out = scratch / f"{run_id}_{vec.replace('(', '_').replace(')', '').replace('#', '')}.txt"
            if out.exists():
                out.unlink()
            if self.command(f"wrdata {out.as_posix()} {vec}") != 0 or not out.exists():
                raise RuntimeError(f"wrdata 失败：{vec}\n" + "\n".join(self.log[-12:]))
            result[vec] = _parse_wrdata(out)
        return result


def _parse_wrdata(path: Path) -> list[tuple[float, float]]:
    pts = []
    for line in path.read_text(encoding="ascii", errors="replace").splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) < 2:
            continue
        try:
            pts.append((float(parts[0]), float(parts[1])))
        except ValueError:
            continue
    return pts


def run_file(cir_path: Path, vectors: list[str]) -> dict[str, list[tuple[float, float]]]:
    """便捷入口：读取 .cir 文件并执行。"""
    ng = Ngspice()
    return ng.run_netlist(cir_path.read_text(encoding="ascii"), vectors, tag=cir_path.stem[:20])
