"""Original rule-based phrase composition, using integer eighth-note ticks."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Event:
    tick: int
    duration: int
    pitch: int
    velocity: int
    role: str

def compose(tonic=50, intervals=(0,2,3,5,7,9,10), bars=8):
    if bars<4 or bars%4 or not 36<=tonic<=60:
        raise ValueError("four-bar groups and low tonic required")
    if len(intervals)!=7 or intervals[0]!=0 or tuple(sorted(set(intervals)))!=tuple(intervals) or intervals[-1]>=12:
        raise ValueError("seven ascending scale degrees required")
    events=[]
    # Each four-bar period: statement, open question, development, closed answer.
    patterns=((0,1,2,4,2),(1,2,3,4),(2,3,5,4,3),(4,3,2,1,0))
    starts=((0,1,2,4,6),(0,2,3,5),(0,1,3,4,6),(0,1,2,3,4))
    for b in range(bars):
        phase=b%4
        degrees=patterns[phase]
        ticks=starts[phase]
        for i,(d,t) in enumerate(zip(degrees,ticks)):
            end=ticks[i+1] if i+1<len(ticks) else (8 if phase==3 else 7)
            events.append(Event(b*8+t,end-t,tonic+intervals[d],82+(8 if d==5 else 0),"solo" if phase<2 else "answer"))
        for t in (0,4):
            events.append(Event(b*8+t,3,tonic-12,65,"bass"))
        for t in (1,5):
            for d in (0,4):
                events.append(Event(b*8+t,2,tonic+intervals[d]+12,48,"accompaniment"))
        for t in range(8):
            events.append(Event(b*8+t,1,36 if t%4==0 else 42,85 if t%4==0 else 48,"pulse"))
    return sorted(events,key=lambda e:(e.tick,e.role,e.pitch))
