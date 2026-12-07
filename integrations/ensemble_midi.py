"""Export the shared-clock ensemble, preserving the drum channel and tempo."""
from pathlib import Path
from core.ensemble import arrange

def export(destination,bpm=52,**kwargs):
    import pretty_midi
    notes=arrange(bpm=bpm,**kwargs)
    score=pretty_midi.PrettyMIDI(initial_tempo=bpm,resolution=960)
    tracks={}
    for n in notes:
        key=(n.track,n.program,n.drum)
        if key not in tracks:
            tracks[key]=pretty_midi.Instrument(n.program,is_drum=n.drum,name=n.track)
        tracks[key].notes.append(pretty_midi.Note(n.velocity,n.pitch,n.start,n.end))
    score.instruments.extend(tracks.values())
    with Path(destination).open("xb") as f:
        score.write(f)
    return {"tracks":len(tracks),"notes":len(notes),"bpm":bpm}
