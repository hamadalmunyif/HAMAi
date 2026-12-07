"""Dependency-free variation of HAMAi phrase scores; no learned weights."""
from dataclasses import replace
from random import Random
from core.phrase_composer import compose

def develop(seed=7, tonic=50, intervals=(0,2,3,5,7,9,10), bars=16):
    events=compose(tonic,intervals,bars)
    rng=Random(seed)
    scale=[tonic+i for i in intervals]
    out=[]
    for e in events:
        bar=e.tick//8
        if e.role in ("solo","answer") and bar%4!=3 and bar>=4 and e.duration>=2 and rng.random()<.6:
            idx=scale.index(e.pitch)
            neighbor=scale[max(0,min(6,idx+rng.choice((-1,1))))]
            out.extend((replace(e,duration=1,pitch=neighbor,velocity=e.velocity-12),
                        replace(e,tick=e.tick+1,duration=e.duration-1)))
        elif e.role=="accompaniment":
            # Thin chord voicings while the lead is active.
            active=any(n.role in ("solo","answer") and n.tick<=e.tick<n.tick+n.duration for n in events)
            out.append(replace(e,velocity=35 if active else 56))
        else:
            out.append(e)
    return sorted(out,key=lambda e:(e.tick,e.role,e.pitch))
