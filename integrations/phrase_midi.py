"""Local MIDI bridge for Basic Pitch and FluidSynth-compatible MIDI."""
from core.articulation_transfer import Note, transfer

PROGRAMS={"oud":24,"piano":0,"qanun":15,"rababa":40,"violin":40,"ney":73,"accordion":21,"sax":66}

def convert(source, destination, target, tremolo=False):
    import pretty_midi as pm
    from pathlib import Path
    if Path(source).resolve()==Path(destination).resolve() or Path(destination).exists():
        raise ValueError("destination must be new")
    midi=pm.PrettyMIDI(str(source))
    tracks=[i for i in midi.instruments if not i.is_drum and i.notes]
    if len(tracks)!=1 or tracks[0].pitch_bends:
        raise ValueError("requires one melodic track without pitch bends; microtonal bridge pending")
    notes=[Note(n.start,n.end,(n.pitch-69)*100,n.velocity/127) for n in tracks[0].notes]
    result=transfer(notes,target,tuning="12tet",tremolo=tremolo)
    out=pm.PrettyMIDI()
    inst=pm.Instrument(PROGRAMS[target],name=target+" (GM approximation)")
    for n in result:
        inst.notes.append(pm.Note(max(1,round(n.velocity*127)),round(n.cents/100)+69,n.start,n.end))
    out.instruments.append(inst)
    out.write(str(destination))
    return {"input_notes":len(notes),"output_notes":len(result),"tuning":"12tet","requires_audition":True}
