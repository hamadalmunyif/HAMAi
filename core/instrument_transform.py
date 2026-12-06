"""Instrument transformation planning, not audio inference."""
from dataclasses import dataclass

FAMILIES = {
    "oud":"plucked", "qanun":"plucked", "semsimiyya":"plucked",
    "guitar":"plucked", "violin":"bowed", "rababa":"bowed",
    "cello":"bowed", "strings":"bowed", "piano":"keys",
    "organ":"keys", "accordion":"reeds", "ney":"winds",
    "mizmar":"winds", "saxophone":"winds", "zir":"percussion",
    "duff":"percussion", "bongos":"percussion", "drums":"percussion",
}
MODES = ("faithful","idiomatic","harmonized","rhythmic","hybrid","morph")

@dataclass(frozen=True)
class TransformPlan:
    source: str
    targets: tuple
    mode: str = "faithful"
    tuning: str = "preserve_cents"

    def __post_init__(self):
        if self.source not in FAMILIES or not isinstance(self.targets,tuple) or not self.targets:
            raise ValueError("invalid instruments")
        if any(t not in FAMILIES for t in self.targets):
            raise ValueError("unknown target")
        if self.mode not in MODES or self.tuning not in ("preserve_cents","12tet"):
            raise ValueError("invalid mode or tuning")
        if self.mode in ("hybrid","morph") and len(self.targets)<2:
            raise ValueError("multiple targets required")
        if self.mode not in ("hybrid","morph") and len(self.targets)!=1:
            raise ValueError("single target required")

    def requirements(self):
        rhythmic = FAMILIES[self.source]=="percussion"
        return {"source_isolation":True,"preserve_timeline":True,
                "preserve_other_sources":True,
                "extract_pitch_contour":not rhythmic,
                "extract_onsets_and_dynamics":True,
                "microtonal_renderer":not rhythmic and self.tuning=="preserve_cents",
                "explicit_arrangement_change":self.mode!="faithful",
                "audition_target_and_residual":True,
                "ready":False}
