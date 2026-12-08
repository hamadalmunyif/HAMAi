"""Deterministic phrase search with explicit range and rhythmic constraints."""
from dataclasses import dataclass
from core.melodic_wheel import Note,wheel
@dataclass(frozen=True)
class Brief:
    tonic:int=52
    low:int=48
    high:int=60
    bpm:int=66
    beats:float=8
def compose(notes,brief=Brief()):
    if not 0<=brief.low<=brief.tonic<=brief.high<=127 or not 20<=brief.bpm<=240 or brief.beats<=0:
        raise ValueError("Invalid brief")
    variants=wheel(notes,tonic=brief.tonic)
    results=[]
    for name,phrase in variants.items():
        if any(not brief.low<=n.midi<=brief.high for n in phrase): continue
        total=sum(n.beats for n in phrase)
        fitted=tuple(Note(n.midi,n.beats*brief.beats/total) for n in phrase)
        leaps=sum(abs(a.midi-b.midi) for a,b in zip(fitted,fitted[1:]))
        cadence=abs(fitted[-1].midi-brief.tonic)
        score=100-2*leaps-3*cadence
        results.append({"name":name,"score":score,"notes":[{"midi":n.midi,"beats":n.beats} for n in fitted],"duration_seconds":brief.beats*60/brief.bpm})
    return sorted(results,key=lambda r:(-r["score"],r["name"]))
