"""Capability registry: only verified engines can be selected."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Engine:
    name: str
    capabilities: tuple
    revision: str = ""
    license_reviewed: bool = False
    smoke_passed: bool = False
    benchmark_passed: bool = False
    @property
    def ready(self):
        return bool(self.revision and self.license_reviewed and self.smoke_passed and self.benchmark_passed)

def select_engine(engines, capability):
    for engine in engines:
        if capability in engine.capabilities and engine.ready:
            return engine
    raise RuntimeError("No verified engine for "+capability)
