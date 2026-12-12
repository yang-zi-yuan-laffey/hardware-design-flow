"""3.2 软件在环：用合成音频驱动 检测器 + 状态机，验证行为。

运行：python test_sim.py
"""

from __future__ import annotations

import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from detector import CANDIDATES_HZ, Decoder, DetectorConfig  # noqa: E402
from fsm import (  # noqa: E402
    CMD_HEARTBEAT, CMD_HIGH, CMD_LOW, CMD_STOP, CMD_TIMER30,
    STATE_HIGH, STATE_IDLE, STATE_LOW, FanFSM,
)

FS = 16000
WIN = 256                      # 16 ms @16k
WIN_MS = WIN * 1000 // FS

random.seed(7)


# ---------------- 信号生成 ----------------

def tone(freq: float, ms: int, amp: float = 0.5) -> list[float]:
    n = FS * ms // 1000
    return [amp * math.sin(2 * math.pi * freq * i / FS) for i in range(n)]


def silence(ms: int) -> list[float]:
    return [0.0] * (FS * ms // 1000)


def music_like(ms: int, level_rms: float = 0.0135) -> list[float]:
    """宽频内容：多个随机频率叠加，模拟音乐/语音。

    level_rms 默认 0.0135 = 满音量命令音（差分 191 mVpp）的 RMS。
    早期版本用 0.05~0.2 的幅度，比真实命令信号响 10~30 倍，
    那等于在测“极大音量下的音乐”，不具代表性。
    """
    n = FS * ms // 1000
    parts = [
        (random.uniform(200, 6000), random.uniform(0.05, 0.2), random.uniform(0, 6.28))
        for _ in range(6)
    ]
    raw = []
    for i in range(n):
        t = i / FS
        raw.append(sum(a * math.sin(2 * math.pi * f * t + ph) for f, a, ph in parts))
    cur = math.sqrt(sum(v * v for v in raw) / len(raw)) or 1.0
    k = level_rms / cur
    return [v * k + random.uniform(-0.003, 0.003) for v in raw]


def double_beep(freq: float, on_ms: int = 100, gap_ms: int = 50, amp: float = 0.5) -> list[float]:
    return tone(freq, on_ms, amp) + silence(gap_ms) + tone(freq, on_ms, amp)


# ---------------- 仿真引擎 ----------------

def run(
    segments: list[tuple[list[float], str]],
    cfg: DetectorConfig | None = None,
    heartbeat_every_s: float | None = None,
) -> dict:
    cfg = cfg or DetectorConfig(fs=FS, window=WIN)
    det = Decoder(cfg=cfg)
    fsm = FanFSM()

    buf: list[float] = []
    now_s = 0.0
    commands: list[tuple[float, int]] = []

    # 把分段信号拼起来，同时记录每段的归属（用于心跳注入）
    for samples, _label in segments:
        buf.extend(samples)

    total_windows = len(buf) // WIN
    for w in range(total_windows):
        now_s = (w + 1) * WIN_MS / 1000.0
        chunk = buf[w * WIN:(w + 1) * WIN]
        freq = det.feed(chunk)
        if freq is not None:
            commands.append((now_s, freq))
            fsm.on_command(freq, now_s)
        fsm.tick(WIN_MS / 1000.0, now_s)

    return {"fsm": fsm, "commands": commands, "duration_s": now_s}


def summary(res: dict) -> str:
    fsm: FanFSM = res["fsm"]
    cmds = ", ".join(f"{f}Hz@{t:.2f}s" for t, f in res["commands"]) or "无"
    return f"末状态={fsm.state} 占空比={fsm.duty}% 命令={cmds} 时长={res['duration_s']:.1f}s"


# ---------------- 测试用例 ----------------

TESTS = []


def test(name, expect, segments, **kw):
    TESTS.append((name, expect, segments, kw))


test("T1 2kHz×300ms -> LOW", STATE_LOW,
     [(tone(2000, 300), "cmd"), (silence(500), "quiet")])
test("T2 3kHz×300ms -> HIGH", STATE_HIGH,
     [(tone(3000, 300), "cmd"), (silence(500), "quiet")])
test("T3 1kHz×300ms -> IDLE", STATE_IDLE,
     [(tone(1000, 300), "cmd"), (silence(500), "quiet")])
test("T4 先HIGH再1kHz -> IDLE", STATE_IDLE,
     [(tone(3000, 300), "cmd"), (silence(200), "quiet"),
      (tone(1000, 300), "cmd"), (silence(500), "quiet")])
test("T5 音乐 3s -> 不动作", STATE_IDLE,
     [(music_like(3000), "music"), (silence(300), "quiet")])
test("T6 弱信号(40mVpp, 低于门限) -> 不动作", STATE_IDLE,
     [(tone(2000, 300, amp=0.004), "weak"), (silence(300), "quiet")])
test("T7 心跳后长时间静默 -> 超时回IDLE",
     STATE_IDLE,
     [(tone(3000, 300), "cmd"), (silence(200), "quiet"),
      (double_beep(6000), "hb"), (silence(190_000), "quiet")])
test("T8 定时30分钟 -> 到期停", STATE_IDLE,
     [(tone(3000, 300), "cmd"), (silence(200), "quiet"),
      (tone(4000, 300), "cmd"), (silence(30 * 60 * 1000 + 2000), "quiet")])


test("T9 心跳维持存活(每50s一次) -> 保持HIGH", STATE_HIGH,
     [(tone(3000, 300), "cmd"), (silence(200), "quiet")]
     + [(double_beep(6000), "hb"), (silence(49_700), "quiet")] * 4
     + [(silence(1000), "quiet")])


test("T10 五成音量 6kHz 心跳 -> 仍存活", STATE_HIGH,
     [(tone(3000, 300), "cmd"), (silence(200), "quiet")]
     + [(double_beep(6000, amp=0.0096), "hb"), (silence(1000), "quiet")])


def main() -> int:
    cfg = DetectorConfig(fs=FS, window=WIN)
    print(f"采样率 {FS} Hz  窗口 {WIN} 点（{WIN_MS} ms）  频率分辨率 {FS/WIN:.1f} Hz")
    print(f"候选频率 {CANDIDATES_HZ}")
    print("-" * 96)

    ok_cnt = 0
    for name, expect, segs, kw in TESTS:
        res = run(segs, cfg, **kw)
        actual = res["fsm"].state
        ok = actual == expect
        ok_cnt += ok
        print(f"{'PASS' if ok else 'FAIL'}  {name:34s} 期望={expect:5s} 实际={actual:5s}")
        if not ok:
            for line in res["fsm"].log[-6:]:
                print(f"        {line}")

    print("-" * 96)
    print(f"通过 {ok_cnt}/{len(TESTS)}")

    # 关键用例的完整日志
    print("\n=== T7（心跳超时）完整日志 ===")
    res = run(TESTS[6][2], cfg)
    for line in res["fsm"].log:
        print("  " + line)
    print(f"  {summary(res)}")

    return 0 if ok_cnt == len(TESTS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
