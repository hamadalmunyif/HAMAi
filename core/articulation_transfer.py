"""Rule-based cross-instrument articulation; no trained model implied."""
from dataclasses import dataclass
import math

@dataclass(frozen=True)
class Note:
    start: float
    end: float
    cents: float
    velocity: float

PROFILES = {
    "oud": (0.76, 0.085, 0.65),
    "piano": (0.84, 0.095, 0.62),
    "qanun": (0.82, 0.075, 0.68),
    "rababa": (0.98, 0.12, 0.72),
    "violin": (0.98, 0.10, 0.70),
    "ney": (0.91, 0.14, 0.60),
    "accordion": (0.96, 0.11, 0.65),
    "sax": (0.92, 0.13, 0.68),
}

def transfer(notes, target, tuning="preserve_cents", tremolo=False):
    """Preserve phrase boundaries and pitch; adapt gates and repeated attacks.
    Acoustic piano requires explicit 12tet approximation or a retuned renderer.
    """
    gate, stroke, decay = PROFILES[target]
    if tuning not in ("preserve_cents", "12tet"):
        raise ValueError("unknown tuning")
    out = []
    for n in notes:
        if not all(math.isfinite(x) for x in (n.start,n.end,n.cents,n.velocity)):
            raise ValueError("nonfinite note")
        if not 0 <= n.start < n.end or not 0 < n.velocity <= 1:
            raise ValueError("invalid note")
        pitch = round(n.cents/100)*100 if tuning=="12tet" else n.cents
        duration = n.end-n.start
        count = max(1,min(32,int(duration/stroke))) if tremolo and duration>=.3 else 1
        step = duration/count
        for i in range(count):
            start = n.start+i*step
            out.append(Note(start,min(n.end,start+step*gate),pitch,
                            n.velocity*(1 if i%2==0 else decay)))
    return sorted(out,key=lambda n:n.start)
