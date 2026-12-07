"""Rule-based performance adapter; GM programs are approximations, not authentic samples."""
from dataclasses import dataclass
from core.phrase_variation import develop

# GM program, playable MIDI range (conservative), gate, repeated attacks per tick
PROFILES={
"oud":(24,40,76,.76,2),"rababa":(40,48,76,.98,1),
"qanun":(15,48,88,.82,3),"semsimiyya":(46,48,84,.72,2),
"tanbura":(46,40,76,.78,1),"buzuq":(25,48,88,.74,3),
"saz":(105,48,88,.77,3),"joza":(40,48,84,.98,1),
"arabic_violin":(40,55,96,.98,1),"santur":(15,48,88,.70,3),
"classical_guitar":(24,40,84,.85,1),"electric_guitar":(29,40,88,.90,2),
"acoustic_guitar":(25,40,84,.75,1),"electric_bass":(33,28,67,.90,1),
"violin":(40,55,96,.98,1),"viola":(41,48,84,.98,1),
"cello":(42,36,76,.98,1),"contrabass":(43,28,67,.95,1),
"harp":(46,36,96,.90,1),"mandolin":(25,55,88,.78,3),
"banjo":(105,48,84,.68,2),"ukulele":(24,60,84,.65,1),
"piano":(0,21,108,.90,1)}
@dataclass(frozen=True)
class Stroke:
    start: float
    end: float
    pitch: int
    velocity: int
    program: int

def perform(instrument, mode="solo", bpm=92, **kwargs):
    if mode not in ("solo","accompaniment") or not 30<=bpm<=240:
        raise ValueError("invalid mode or tempo")
    program,lo,hi,gate,attacks=PROFILES[instrument]
    roles=("solo","answer") if mode=="solo" else ("accompaniment","bass")
    result=[]
    for e in develop(**kwargs):
        if e.role not in roles: continue
        p=e.pitch
        while p<lo:p+=12
        while p>hi:p-=12
        if not lo<=p<=hi:raise ValueError("unplayable pitch")
        start=e.tick*30/bpm
        length=e.duration*30/bpm
        count=attacks if mode=="solo" and e.duration>=2 and e.tick//8%4!=3 else 1
        for i in range(count):
            step=length/count
            result.append(Stroke(start+i*step,start+(i+gate)*step,p,max(1,e.velocity-i*6),program))
    return sorted(result,key=lambda n:(n.start,n.pitch))
