"""Oud performance planning; pitches are absolute MIDI cents (C-1=0)."""
import math
TUNING=(3600,4100,4500,5000,5500,6000) # C2 F2 A2 D3 G3 C4
def plan(notes,bpm=66,tuning=TUNING,scale_length_mm=600):
    if not 0<bpm<=300 or scale_length_mm<=0: raise ValueError("invalid tempo or scale length")
    result=[]; previous=None; stroke=0
    for n in notes:
        pitch=float(n["pitch_cents"]); beat=float(n["start_beat"]); dur=float(n["duration_beats"])
        if not all(map(math.isfinite,(pitch,beat,dur))) or beat<0 or dur<=0: raise ValueError("invalid note")
        if previous and beat<previous["start_beat"]+previous["duration_beats"]-1e-8: raise ValueError("monophonic input required")
        candidates=[(i,pitch-base) for i,base in enumerate(tuning) if 0<=pitch-base<=1200]
        if not candidates: raise ValueError("pitch outside configured range")
        i,offset=min(candidates,key=lambda x:x[1]/100+ (0 if previous is None or previous["course"]==x[0] else 2))
        gap=beat-(previous["start_beat"]+previous["duration_beats"]) if previous else 1
        delta=pitch-previous["pitch_cents"] if previous else 0
        legato=previous is not None and previous["course"]==i and gap<0.04 and abs(delta)<=300 and delta!=0
        art=("hammer_on" if delta>0 else "pull_off") if legato else "pluck"
        pick=None if legato else ("down" if stroke%2==0 else "up")
        if not legato: stroke+=1
        event=dict(pitch_cents=pitch,start_beat=beat,duration_beats=dur,course=i,
          stop_mm=scale_length_mm*(1-2**(-offset/1200)),articulation=art,pick=pick,
          start_seconds=beat*60/bpm,duration_seconds=dur*60/bpm)
        result.append(event);previous=event
    return result
