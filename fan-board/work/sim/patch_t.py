import pathlib
p = pathlib.Path("test_sim.py")
s = p.read_text(encoding="utf-8")
s = s.replace("from detector import CANDIDATES_HZ, Detector, DetectorConfig",
              "from detector import CANDIDATES_HZ, Decoder, DetectorConfig")
s = s.replace("    cfg = cfg or DetectorConfig(fs=FS, window=WIN)\n    det = Detector(cfg=cfg)",
              "    cfg = cfg or DetectorConfig(fs=FS, window=WIN)\n    det = Decoder(cfg=cfg)")
# T7 里加断言：心跳要被识别
s = s.replace('test("T7 心跳后长时间静默 -> 超时回IDLE",\n     STATE_IDLE,',
              'test("T7 心跳后长时间静默 -> 超时回IDLE",\n     STATE_IDLE,')
# 新增 T9：心跳能刷新存活
s = s.replace('def main() -> int:', '''test("T9 心跳维持存活(每50s一次) -> 保持HIGH", STATE_HIGH,
     [(tone(3000, 300), "cmd"), (silence(200), "quiet")]
     + [(double_beep(6000), "hb"), (silence(49_700), "quiet")] * 4
     + [(silence(1000), "quiet")])


def main() -> int:''')
p.write_text(s, encoding="utf-8")
print("patched")
