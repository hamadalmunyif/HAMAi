"""Optional local pretty_midi adapter; no network or private audio upload."""
from core.string_performance import perform

def export(instrument, destination, mode="solo", bpm=92, **kwargs):
    import pretty_midi
    from pathlib import Path
    score=pretty_midi.PrettyMIDI(initial_tempo=bpm)
    strokes=perform(instrument,mode,bpm,**kwargs)
    track=pretty_midi.Instrument(strokes[0].program,name=instrument)
    for n in strokes:
        track.notes.append(pretty_midi.Note(n.velocity,n.pitch,n.start,n.end))
    score.instruments.append(track)
    with Path(destination).open("xb") as f:
        score.write(f)
