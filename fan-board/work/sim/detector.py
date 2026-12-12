"""音频命令检测：Goertzel + 分频点判定期。

设计要点（仿真验证后确定）：
- 采样 16 kHz：8 kHz 下 2 kHz 与 6 kHz 互为镜像，无法区分
- 窗口 256 点 = 16 ms，频率分辨率 62.5 Hz，1 kHz 间隔足够
- 命令与心跳的判定时长不同：命令 200 ms，心跳 100 ms
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

CANDIDATES_HZ = [1000, 2000, 3000, 4000, 5000, 6000]

# 各命令需要持续多久才算确认
REQUIRED_MS = {
    1000: 200, 2000: 200, 3000: 200,
    4000: 200, 5000: 200,
    6000: 100,   # 心跳只有 100 ms
}


def scalloping_gain(fs: int, freq: float, n: int) -> float:
    """Goertzel 对该频点的幅度响应增益（扇贝损失补偿系数）。

    本项目的候选频点全部落在半格上（k = 0.5 + n*f/fs 恒为 x.5），
    幅度估计只有真实值的 2/π ≈ 0.637，相当于白白损失 3.9 dB 灵敏度。
    这里用一条同频标准正弦实测出该频点的响应，取其倒数作为补偿。
    """
    amp = 0.5
    sig = [amp * math.sin(2.0 * math.pi * freq * i / fs) for i in range(n)]
    p = goertzel_power(sig, fs, freq)
    measured = math.sqrt(max(p, 0.0)) * 2.0 / n
    return measured / amp if measured > 1e-12 else 1.0


def goertzel_power(samples: list[float], fs: int, freq: float) -> float:
    n = len(samples)
    k = 0.5 + n * freq / fs
    omega = 2.0 * math.pi * k / n
    coeff = 2.0 * math.cos(omega)
    s0 = s1 = s2 = 0.0
    for x in samples:
        s0 = x + coeff * s1 - s2
        s2, s1 = s1, s0
    return s1 * s1 + s2 * s2 - coeff * s1 * s2


@dataclass
class DetectorConfig:
    fs: int = 16000
    window: int = 256
    # 归一化幅度门限：0.006 × 5 V = 30 mV 幅度 = 60 mV 差分峰峰（接口 v1.6）
    # 该门限在扇贝损失补偿后成立；未补偿时测得值只有真实值的 0.64 倍
    amp_threshold: float = 0.006
    dominance: float = 0.55       # 目标频点占总功率比例
    ratio: float = 2.5            # 相对次高峰的倍数


@dataclass
class Detector:
    cfg: DetectorConfig = field(default_factory=DetectorConfig)
    _gain: dict[int, float] = field(default_factory=dict)

    def __post_init__(self) -> None:
        # 预计算各频点的扇贝损失补偿系数（一次，之后复用）
        self._gain = {
            f: scalloping_gain(self.cfg.fs, f, self.cfg.window) for f in CANDIDATES_HZ
        }

    def classify(self, samples: list[float]) -> int | None:
        """单窗口判决：返回最可能的候选频率，或 None。"""
        n = len(samples)
        powers = {f: goertzel_power(samples, self.cfg.fs, f) for f in CANDIDATES_HZ}
        total = sum(powers.values()) or 1e-12
        best_f = max(powers, key=powers.get)
        best_p = powers[best_f]
        second_p = max(p for f, p in powers.items() if f != best_f)
        # 除以该频点的响应增益，还原成真实幅度
        amplitude = math.sqrt(best_p) * 2.0 / n / self._gain.get(best_f, 1.0)

        if (
            amplitude >= self.cfg.amp_threshold
            and best_p / total >= self.cfg.dominance
            and best_p >= self.cfg.ratio * second_p
        ):
            return best_f
        return None


@dataclass
class Decoder:
    """把逐窗口判决累积成命令，按频率使用不同判定时长。"""
    cfg: DetectorConfig = field(default_factory=DetectorConfig)
    streak: dict[int, int] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.det = Detector(self.cfg)
        self.win_ms = self.cfg.window * 1000 // self.cfg.fs

    def feed(self, samples: list[float]) -> int | None:
        f = self.det.classify(samples)
        if f is None:
            self.streak.clear()
            return None

        self.streak[f] = self.streak.get(f, 0) + 1
        # 其他频率的连续计数清零（命令必须是单频连续）
        for other in list(self.streak):
            if other != f:
                del self.streak[other]

        if self.streak[f] * self.win_ms >= REQUIRED_MS[f]:
            self.streak.clear()
            return f
        return None
