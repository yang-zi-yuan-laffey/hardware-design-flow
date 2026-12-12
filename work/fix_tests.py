import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\sim\test_sim.py")
s = p.read_text(encoding="utf-8")

old_music = '''def music_like(ms: int) -> list[float]:
    """宽频内容：多个随机频率叠加 + 噪声，模拟音乐/语音。"""
    n = FS * ms // 1000
    parts = [
        (random.uniform(200, 6000), random.uniform(0.05, 0.2), random.uniform(0, 6.28))
        for _ in range(6)
    ]
    out = []
    for i in range(n):
        t = i / FS
        v = sum(a * math.sin(2 * math.pi * f * t + ph) for f, a, ph in parts)
        v += random.uniform(-0.05, 0.05)
        out.append(max(-1.0, min(1.0, v)))
    return out'''

new_music = '''def music_like(ms: int, level_rms: float = 0.0135) -> list[float]:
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
    return [v * k + random.uniform(-0.003, 0.003) for v in raw]'''

assert old_music in s, "music_like 未找到"
s = s.replace(old_music, new_music)

# 新增 T10：五成音量下 6kHz 心跳应能识别
anchor = '''def main() -> int:'''
t10 = '''test("T10 五成音量 6kHz 心跳 -> 仍存活", STATE_HIGH,
     [(tone(3000, 300), "cmd"), (silence(200), "quiet")]
     + [(double_beep(6000, amp=0.0096), "hb"), (silence(1000), "quiet")])


def main() -> int:'''
s = s.replace(anchor, t10, 1)
p.write_text(s, encoding="utf-8")
print("测试已更新")
