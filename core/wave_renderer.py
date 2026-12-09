"""Deterministic reference synthesis, not calibrated physical instruments."""
import math, wave, array, random
from core.wave_intelligence import hz
from core.music_ir import validate

def curve(points, n):
    if not points or points[0][0]!=0 or points[-1][0]!=n:
        raise ValueError("curve must span event")
    if any(not math.isfinite(v) for _,v in points):
        raise ValueError("nonfinite curve")
    if any(a[0]>b[0] for a,b in zip(points,points[1:])):
        raise ValueError("unordered curve")
    j=0
    for i in range(n):
        while j+1<len(points)-1 and i>=points[j+1][0]: j+=1
        a,b=points[j],points[j+1]
        yield a[1]+(b[1]-a[1])*(i-a[0])/max(1,b[0]-a[0])

def render_event(note,family,rate,seed=0):
    n=note["end"]-note["start"]
    w=note["wave"]; c=w["controls"]; rng=random.Random(seed)
    phase=0.
    spectra={"pluck":[1,.5,.28,.16,.09],"hammer":[1,.6,.35,.2],
        "bow":[1,.65,.45,.3,.2],"air_jet":[1,.15,.08],
        "reed":[1,.35,.55,.18,.25],"lip":[1,.7,.5,.3],
        "membrane":[1,.5,.25],"solid":[1,.5,.25],"electronic":[1,.5,.25]}
    ratios={"membrane":[1,1.59,2.14],"solid":[1,2.76,5.4]}
    weights=spectra[family]; partials=ratios.get(family,list(range(1,len(weights)+1)))
    for i,(pitch,amp) in enumerate(zip(curve(w["pitch_curve"],n),curve(w["amplitude_curve"],n))):
        f=hz(pitch); t=i/rate
        phase+=2*math.pi*f/rate
        y=0.
        for k,(r,a) in enumerate(zip(partials,weights)):
            if f*r>=rate*.48: continue
            decay=math.exp(-t*(1+k*.7)*(1+4*c.get("damping",.2))) if family in ("pluck","hammer","membrane","solid") else 1.
            y+=a*decay*math.sin(phase*r)
        if family in ("air_jet","reed","membrane"):
            y+=rng.uniform(-1,1)*(.08 if family!="membrane" else .3*math.exp(-t*60))
        yield y*amp/max(1,sum(weights))*note.get("velocity",80)/127

def render(doc,path):
    validate(doc)
    rate=doc["sample_rate"]; length=doc["duration_samples"]
    mix=array.array("f",[0])*length
    seed=0
    for track in doc["tracks"]:
        for note in track.get("notes",[]):
            for i,y in enumerate(render_event(note,track["wave_family"],rate,seed)):
                mix[note["start"]+i]+=y
            seed+=1
    peak=max((abs(x) for x in mix),default=0)
    gain=.9/max(1,peak)
    pcm=array.array("h",(round(x*gain*32767) for x in mix))
    import sys
    if sys.byteorder!="little": pcm.byteswap()
    with wave.open(str(path),"wb") as out:
        out.setparams((1,2,rate,0,"NONE","not compressed"))
        out.writeframes(pcm.tobytes())
    return {"samples":length,"peak_before_gain":peak,"events":seed}
