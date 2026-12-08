"""Hand-authored phrase transfer across nine excitation families."""
from core.wave_intelligence import enrich, family_for
from core.wave_renderer import render

PLAYERS=("oud","piano","violin","nay","saxophone","trumpet","zir","marimba","synth")
# E half-flat, F, G, Ab, B, C, D; approximate Huzam.
PHRASE=((0,0,.75),(0.75,150,.25),(1,350,1),(2,450,.5),(2.5,750,.5),(3,350,1),(4,150,.5),(4.5,0,1.5))
def demo(rate=24000,bpm=100):
    beat=60/bpm
    tracks=[]
    def event(t,d,p,v):
        return {"start":round(t*beat*rate),"end":round((t+d)*beat*rate),"pitch_cents":p,"velocity":v}
    for j,name in enumerate(PLAYERS):
        family=family_for(name); notes=[]
        for t,p,d in PHRASE:
            start=j*8+t
            if family=="membrane":
                for k in range(2): notes.append(event(start+k*.25,.2,3600 if k==0 else 4800,75))
            elif family=="hammer":
                for k,offset in enumerate((0,350,1200)):
                    notes.append(event(start+k*.06,max(.1,d-k*.06),6350+p+offset,60))
            elif family=="pluck":
                count=3 if d>=.75 else 1
                for k in range(count): notes.append(event(start+k*d/count,d/count*.94,6350+p,85-k*8))
            else: notes.append(event(start,d*.94,6350+p,76))
        tracks.append({"id":name,"notes":notes})
    # Independent uninterrupted pulse across all nine demonstrations.
    tracks.append({"id":"pulse","notes":[event(i*.5,.18,3600 if i%2==0 else 4800,40) for i in range(144)]})
    doc=enrich({"schema":1,"sample_rate":rate,"duration_samples":round(73*beat*rate),"tracks":tracks},
               {**{n:n for n in PLAYERS},"pulse":"zir"})
    for tr in doc["tracks"]:
        if tr["wave_family"] in ("bow","reed","air_jet","lip"):
            for note in tr["notes"]:
                n=note["end"]-note["start"]; p=note["pitch_cents"]
                note["wave"]["pitch_curve"]=[[0,p-35],[n//5,p],[n//2,p+12],[n,p]]
    return doc
if __name__=="__main__":
    import sys
    print(render(demo(),sys.argv[1] if len(sys.argv)>1 else "wave_demo.wav"))
