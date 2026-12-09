"""Symbolic melodic transformations; input pitches must be transcribed first."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Note:
    midi: int
    beats: float

def wheel(notes, tonic=52, scale=(0,2,3,5,7,8,10)):
    notes=tuple(notes)
    if not notes or any(not 0<=n.midi<=127 or not 0<n.beats<=64 for n in notes):
        raise ValueError("invalid phrase")
    allowed=[p for p in range(128) if (p-tonic)%12 in scale]
    def snap(p):
        return min(allowed,key=lambda x:(abs(x-p),x))
    def transform(pitches, durations):
        return tuple(Note(snap(p),d) for p,d in zip(pitches,durations))
    p=[n.midi for n in notes]; d=[n.beats for n in notes]
    return {
        "original":notes,
        "retrograde":tuple(reversed(notes)),
        "inversion":transform([2*p[0]-x for x in p],d),
        "low_register":transform([x-12 for x in p],d),
        "augmentation":transform(p,[x*2 for x in d]),
        "diminution":transform(p,[x/2 for x in d]),
        "answer":transform([x+7 for x in p[:-1]]+[tonic],d),
        "rotation":tuple(notes[1:]+notes[:1]),
    }
