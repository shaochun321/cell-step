from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class SimClock:
    dt_phys: float
    t_end: float
    step_index: int = 0

    @property
    def t(self) -> float:
        return self.step_index * self.dt_phys

    def done(self) -> bool:
        return self.t > self.t_end + 1e-12

    def tick(self) -> None:
        self.step_index += 1


@dataclass(slots=True)
class PeriodicGate:
    interval: float
    _next_due: float = field(default=0.0)

    def due(self, t: float) -> bool:
        if t + 1e-12 < self._next_due:
            return False
        while self._next_due <= t + 1e-12:
            self._next_due += self.interval
        return True


@dataclass(slots=True)
class MultiRateScheduler:
    dt_project: float
    dt_neural: float
    dt_record: float
    project_gate: PeriodicGate = field(init=False)
    neural_gate: PeriodicGate = field(init=False)
    record_gate: PeriodicGate = field(init=False)

    def __post_init__(self) -> None:
        self.project_gate = PeriodicGate(self.dt_project)
        self.neural_gate = PeriodicGate(self.dt_neural)
        self.record_gate = PeriodicGate(self.dt_record)

    def project_due(self, t: float) -> bool:
        return self.project_gate.due(t)

    def neural_due(self, t: float) -> bool:
        return self.neural_gate.due(t)

    def record_due(self, t: float) -> bool:
        return self.record_gate.due(t)
