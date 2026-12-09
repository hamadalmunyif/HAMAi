"""Wave performance contract. Reference controls, not a physical renderer."""
import math
from core.music_ir import validate

FAMILIES = {
 "pluck": ("oud","electric_oud","guitar","electric_guitar","qanun","simsimiyya","zamzamiya","sitar","pipa","harp","lyre","baglama"),
 "hammer": ("piano","santur","dulcimer"),
 "bow": ("violin","electric_violin","viola","cello","electric_cello","contrabass","rababa","joza","erhu"),
 "air_jet": ("nay","flute","piccolo","shakuhachi"),
 "reed": ("saxophone","clarinet","oboe","bassoon","mizmar","accordion"),
 "lip": ("trumpet","horn","trombone","tuba"),
 "membrane": ("zir","tar","duff","misqa","drums","bongos","conga","tabla","djembe","riq"),
 "solid": ("bell","marimba","vibraphone","steel_drum","cymbal","clave"),
 "electronic": ("synth","organ","electric_bass"),
}
CONTROLS = {
 "pluck": {"position":.18,"force":.65,"damping":.2,"coupling":.1},
 "hammer":{"velocity":.65,"pedal":.3,"damping":.2},
 "bow":{"pressure":.5,"speed":.5,"position":.15},
 "air_jet":{"pressure":.5,"jet_angle":.5,"noise":.12},
 "reed":{"pressure":.5,"stiffness":.5,"aperture":.5},
 "lip":{"pressure":.5,"lip_tension":.5},
 "membrane":{"position":.3,"force":.65,"damping":.4},
 "solid":{"position":.4,"hardness":.5,"damping":.2},
 "electronic":{"drive":.2,"filter":.6,"feedback":.1},
}
# Approximate first ajnas; Huzam upper register requires contextual intonation.
AJNAS={"rast":[0,200,350,500],"bayati":[0,150,300,500],
"saba":[0,150,300,400],"hijaz":[0,100,400,500],
"nahawand":[0,200,300,500],"kurd":[0,100,300,500],
"ajam":[0,200,400,500],"sikah":[0,150,350]}
def hz(cents):
    return 440*2**((cents-6900)/1200)
def wave_metrics(cents, seconds, air_speed=343):
    f=hz(cents)
    return {"hz":f,"period_seconds":1/f,"air_wavelength_m":air_speed/f,"cycles":f*seconds}
def family_for(instrument):
    for family,names in FAMILIES.items():
        if instrument in names: return family
    raise ValueError("unregistered instrument: "+instrument)
def enrich(doc, instruments):
    """Preserve v1 timing. Explicit mapping required; no guessed instrument."""
    import copy
    out=copy.deepcopy(validate(doc))
    for track in out["tracks"]:
        if not track.get("notes"): continue
        instrument=instruments[track["id"]]
        family=family_for(instrument)
        track["wave_family"]=family
        track["instrument"]=instrument
        for note in track["notes"]:
            n=note["end"]-note["start"]
            rate=out["sample_rate"]
            pitch=note["pitch_cents"]
            attack=min(n//3,round(rate*(.08 if family in ("bow","reed","air_jet","lip") else .008)))
            release=min(n//3,round(rate*.12))
            note["wave"]={"reference_hz":hz(pitch),"pitch_curve":[[0,pitch],[n,pitch]],
                "amplitude_curve":[[0,0],[attack,1],[n-release,.65],[n,0]],
                "controls":dict(CONTROLS[family]),"phase_policy":"continuous_within_event",
                "metrics":wave_metrics(pitch,n/rate),"evidence":"heuristic"}
    return out
def build(lines,instruments,bpm=100,sample_rate=48000):
    from core.studio_pipeline import build as symbolic_build
    return enrich(symbolic_build(lines,bpm,sample_rate),instruments)
