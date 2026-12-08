"""Original symbolic call-response planner; no external code or samples."""
import math
def dialogue(motif, scale, bars=8, bpm=66):
    if not motif or not scale or not isinstance(bars,int) or not 1<=bars<=256 or not math.isfinite(bpm) or bpm<=0:
        raise ValueError("invalid musical input")
    scale=sorted(set(scale))
    if any(n not in scale for n in motif):
        raise ValueError("motif outside scale")
    events=[]
    for bar in range(bars):
        question=list(motif)
        answer=[scale[max(0,scale.index(n)-1)] for n in reversed(question)]
        if bar%2: answer[-1]=scale[0]
        for agent,notes,offset in [("string_a",question,0),("string_b",answer,2)]:
            step=2/len(notes)
            for i,n in enumerate(notes):
                events.append(dict(agent=agent,beat=bar*4+offset+i*step,duration=step*.85,pitch_cents=n))
        for i in range(8):
            events.append(dict(agent="pulse",beat=bar*4+i/2,duration=.1,accent="dum" if i%4==0 else "tak"))
    return sorted(events,key=lambda e:e["beat"])
