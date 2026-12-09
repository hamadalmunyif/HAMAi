"""Extract measurable orchestration features from local MusicXML using music21."""
from collections import Counter
from pathlib import Path
import hashlib
import json

def study(path):
    from music21 import converter, note, chord, dynamics
    path = Path(path)
    score = converter.parse(str(path))
    parts = []
    for part in score.parts:
        flat = part.flatten()
        events = list(flat.notes)
        durations = Counter(str(n.duration.quarterLength) for n in events)
        arts = Counter(type(a).__name__ for n in events for a in n.articulations)
        pitches = [float(p.ps) for n in events for p in n.pitches]
        starts = Counter(float(n.offset) for n in events)
        parts.append(dict(name=part.partName or str(part.id), events=len(events),
            duration_histogram=dict(durations), articulations=dict(arts),
            pitch_range=[min(pitches),max(pitches)] if pitches else None,
            chord_events=sum(isinstance(n,chord.Chord) for n in events),
            dynamics=[dict(beat=float(d.offset),value=d.value) for d in flat.getElementsByClass(dynamics.Dynamic)],
            onset_beats=sorted(starts), duration_beats=float(part.highestTime)))
    return dict(source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        parts=parts, duration_beats=float(score.highestTime),
        status="measured_not_trained")

if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("score")
    p.add_argument("output")
    a=p.parse_args()
    Path(a.output).write_text(json.dumps(study(a.score),ensure_ascii=False,indent=2),encoding="utf-8")
