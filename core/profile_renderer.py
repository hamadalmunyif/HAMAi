"""Profile-driven reference renderer; parameters are heuristic."""
import math, random, wave, array, sys
from core.wave_renderer import curve
from core.wave_intelligence import hz
from core.instrument_wave_profiles import profile
from core.music_ir import validate

def voice(note,instrument,rate,seed):
    p=profile(instrument); w=note["wave"]; n=note["end"]-note["start"]
    sustained=p["excitation"] in ("bow","reed","air_jet")
    phase=other=0.; rng=random.Random(seed)
    weights=p["partials"]; detune=2**(p.get("detune_cents",0)/1200)
    for i,(pitch,amp) in enumerate(zip(curve(w["pitch_curve"],n),curve(w["amplitude_curve"],n))):
        t=i/rate
        pitch+=p.get("vibrato_cents",0)*math.sin(2*math.pi*p.get("vibrato_hz",0)*t)*min(1,t/.2)
        f=hz(pitch); phase+=2*math.pi*f/rate; other+=2*math.pi*f*detune/rate
        y=0.
        for k,a in enumerate(weights,1):
            r=([1,1.59,2.14][k-1] if p["excitation"]=="membrane" else k)
            if f*r*detune>=rate*.48: continue
            d=1 if sustained else math.exp(-t*(1+.25*(k-1))/p["decay"])
            y+=a*d*(math.sin(phase*r)+.5*math.sin(other*r))/1.5
        if p["excitation"] in ("reed","air_jet","membrane"):
            y+=rng.uniform(-1,1)*(.06 if sustained else .25*math.exp(-t*70))
        yield y/sum(weights)*amp*min(1,t/p["attack"])*note.get("velocity",80)/127

def render(doc,path):
    validate(doc); rate=doc["sample_rate"]; mix=array.array("f",[0])*doc["duration_samples"]; seed=0
    for track in doc["tracks"]:
        for note in track.get("notes",[]):
            for i,x in enumerate(voice(note,track["instrument"],rate,seed)):
                mix[note["start"]+i]+=x
            seed+=1
    peak=max(map(abs,mix),default=0); gain=.9/max(1,peak)
    pcm=array.array("h",(round(x*gain*32767) for x in mix))
    if sys.byteorder!="little": pcm.byteswap()
    with wave.open(str(path),"wb") as f:
        f.setparams((1,2,rate,0,"NONE","not compressed")); f.writeframes(pcm.tobytes())
    return {"events":seed,"samples":len(mix),"peak":peak}
