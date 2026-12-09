"""Validate symbolic dialogue before rendering."""
import math
def validate(events, bars, subdivision=2):
    if not isinstance(bars,int) or bars<1 or subdivision not in (1,2,4):
        raise ValueError("invalid grid")
    for e in events:
        if not math.isfinite(e["beat"]) or not 0<=e["beat"]<bars*4:
            raise ValueError("event outside grid")
    pulse=sorted(e["beat"] for e in events if e["agent"]=="pulse")
    expected=[i/subdivision for i in range(bars*4*subdivision)]
    grid=len(pulse)==len(expected) and all(abs(a-b)<1e-8 for a,b in zip(pulse,expected))
    handoffs=[]
    for bar in range(bars):
        q=sorted((e for e in events if e["agent"]=="string_a" and bar*4<=e["beat"]<bar*4+2),key=lambda e:e["beat"])
        a=sorted((e for e in events if e["agent"]=="string_b" and bar*4+2<=e["beat"]<bar*4+4),key=lambda e:e["beat"])
        handoffs.append(bool(q and a and (q[-1]["pitch_cents"]-a[0]["pitch_cents"])%1200==0))
    return {"pulse_grid_pass":grid,"pitch_handoffs":sum(handoffs),"bars":bars,"scope":"symbolic_only"}
