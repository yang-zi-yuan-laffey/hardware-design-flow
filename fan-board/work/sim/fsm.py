"""风扇状态机（主机侧仿真版）。"""

from __future__ import annotations

from dataclasses import dataclass, field

CMD_STOP, CMD_LOW, CMD_HIGH, CMD_TIMER30, CMD_RESET, CMD_HEARTBEAT = (
    1000, 2000, 3000, 4000, 5000, 6000,
)

STATE_IDLE, STATE_LOW, STATE_HIGH = "IDLE", "LOW", "HIGH"

DUTY = {STATE_IDLE: 0, STATE_LOW: 50, STATE_HIGH: 100}


@dataclass
class FanFSM:
    heartbeat_timeout_s: float = 180.0
    timer_s: float = 0.0
    state: str = STATE_IDLE
    last_alive_s: float = 0.0
    log: list[str] = field(default_factory=list)

    def on_command(self, freq: int, now_s: float) -> None:
        self.last_alive_s = now_s  # 任何有效命令都刷新存活

        if freq == CMD_HEARTBEAT:
            self.log.append(f"[HB  ] {now_s:7.2f}s alive")
            return
        if freq == CMD_STOP:
            self._set(STATE_IDLE, now_s, "STOP")
        elif freq == CMD_LOW:
            self._set(STATE_LOW, now_s, "LOW")
        elif freq == CMD_HIGH:
            self._set(STATE_HIGH, now_s, "HIGH")
        elif freq == CMD_TIMER30:
            self.timer_s = 30 * 60
            self.log.append(f"[CMD ] {now_s:7.2f}s TIMER30 ({self.state})")
        elif freq == CMD_RESET:
            self.timer_s = 0
            self._set(STATE_IDLE, now_s, "RESET")

    def _set(self, state: str, now_s: float, why: str) -> None:
        if state != self.state:
            self.log.append(f"[CMD ] {now_s:7.2f}s {why} -> {self.state} => {state}")
            self.state = state

    def tick(self, dt_s: float, now_s: float) -> None:
        if self.timer_s > 0:
            self.timer_s -= dt_s
            if self.timer_s <= 0:
                self.timer_s = 0
                self._set(STATE_IDLE, now_s, "TIMER")
        if self.state != STATE_IDLE and (now_s - self.last_alive_s) > self.heartbeat_timeout_s:
            self.log.append(f"[ERR ] {now_s:7.2f}s heartbeat lost")
            self._set(STATE_IDLE, now_s, "HB_LOST")

    @property
    def duty(self) -> int:
        return DUTY[self.state]
