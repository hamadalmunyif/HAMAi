"""Shared-clock ensemble score. GM patches are proxies, not acoustic models."""
from dataclasses import dataclass
from core.phrase_variation import develop
from core.string_performance import PROFILES

WIND_KEYS={"ney":(73,60,84,.88,1),"mizmar":(68,55,84,.85,1),
"sax":(66,48,84,.90,1),"trumpet":(56,55,84,.85,1),
"trombone":(57,40,72,.90,1),"organ":(19,36,96,.95,1),
"accordion":(21,48,84,.94,1),"steelpan":(114,48,84,.75,2)}
@dataclass(frozen=True)
class Note:
    track:str
    program:int
    drum:bool
    start:float
    end:float
    pitch:int
    velocity:int

def arrange(bpm=52,bars=16,seed=7,leaders=("oud","rababa","ney","qanun")):
    if not 30<=bpm<=120 or not leaders: raise ValueError("invalid clock or leaders")
    profiles={**PROFILES,**WIND_KEYS}
    if any(n not in profiles for n in leaders): raise ValueError("unknown leader")
    events=develop(seed=seed,bars=bars)
    notes=[]
    tick=30/bpm
    for e in events:
        if e.role=="pulse":
            notes.append(Note("pulse",0,True,e.tick*tick,(e.tick+.65)*tick,e.pitch,e.velocity))
            continue
        name=leaders[(e.tick//32)%len(leaders)] if e.role in ("solo","answer") else ("electric_bass" if e.role=="bass" else "piano")
        program,lo,hi,gate,attacks=profiles[name]
        p=e.pitch
        while p<lo:p+=12
        while p>hi:p-=12
        if not lo<=p<=hi:raise ValueError("unplayable")
        count=attacks if e.role in ("solo","answer") and e.duration>=2 and e.tick//8%4!=3 else 1
        step=e.duration*tick/count
        for i in range(count):
            start=e.tick*tick+i*step
            notes.append(Note(name,program,False,start,start+gate*step,p,max(1,e.velocity-i*6)))
    return sorted(notes,key=lambda n:(n.start,n.track,n.pitch))
