"""Portable artistic preferences, not measured audio features."""
from dataclasses import dataclass, asdict

@dataclass(frozen=True)
class MusicDNA:
    bpm: int = 48
    continuous_pulse: bool = True
    register: str = "low"
    expression: str = "soft-plaintive"
    tuning: str = "preserve_cents"
    choir: str = "light"
    def __post_init__(self):
        if type(self.bpm) is not int or not 20 <= self.bpm <= 240:
            raise ValueError("invalid bpm")
        if type(self.continuous_pulse) is not bool:
            raise ValueError("invalid pulse")
        for value, allowed in (
            (self.register, ("low","natural")),
            (self.expression, ("soft-plaintive","natural","festive")),
            (self.tuning, ("preserve_cents","12tet")),
            (self.choir, ("none","light","sustain"))):
            if value not in allowed:
                raise ValueError("invalid preference")
    def export(self):
        return {"schema":1,"kind":"artistic_preferences",**asdict(self)}
