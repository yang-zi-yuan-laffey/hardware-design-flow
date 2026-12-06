"""验证链路：pcbnew 脚本生成板子 -> kicad-cli DRC。

只验证"能不能程序化产出一块合法 PCB 并跑 DRC"，不追求设计质量。
"""

import pcbnew

MM = 1_000_000  # 1 mm = 1e6 nm


def mm(x: float) -> int:
    return int(round(x * MM))


def build() -> pcbnew.BOARD:
    b = pcbnew.BOARD()
    b.SetCopperLayerCount(2)

    # 板框 20 x 15 mm
    corners = [(0, 0), (20, 0), (20, 15), (0, 15)]
    for (x0, y0), (x1, y1) in zip(corners, corners[1:] + corners[:1]):
        seg = pcbnew.PCB_SHAPE(b)
        seg.SetShape(pcbnew.SHAPE_T_SEGMENT)
        seg.SetStart(pcbnew.VECTOR2I(mm(x0), mm(y0)))
        seg.SetEnd(pcbnew.VECTOR2I(mm(x1), mm(y1)))
        seg.SetLayer(pcbnew.Edge_Cuts)
        seg.SetWidth(mm(0.1))
        b.Add(seg)

    # 放一个 0603 电阻
    lib = r"D:\Program Files\KiCad\10.0\share\kicad\footprints\Resistor_SMD.pretty"
    fp = pcbnew.FootprintLoad(lib, "R_0603_1608Metric")
    if fp is None:
        raise RuntimeError("封装加载失败")
    fp.SetPosition(pcbnew.VECTOR2I(mm(10), mm(7.5)))
    b.Add(fp)

    # 建一个网络，画两段走线
    net = pcbnew.NETINFO_ITEM(b, "N1")
    b.Add(net)

    for (x0, y0, x1, y1) in [(10, 7.5, 14, 7.5), (14, 7.5, 14, 11)]:
        t = pcbnew.PCB_TRACK(b)
        t.SetStart(pcbnew.VECTOR2I(mm(x0), mm(y0)))
        t.SetEnd(pcbnew.VECTOR2I(mm(x1), mm(y1)))
        t.SetWidth(mm(0.25))
        t.SetLayer(pcbnew.F_Cu)
        t.SetNet(net)
        b.Add(t)

    return b


if __name__ == "__main__":
    import sys

    out = sys.argv[1] if len(sys.argv) > 1 else "smoke.kicad_pcb"
    board = build()
    pcbnew.SaveBoard(out, board)
    print("saved:", out)
    print("tracks:", len(list(board.GetTracks())))
    print("footprints:", len(list(board.GetFootprints())))
