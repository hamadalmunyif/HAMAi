"""Validate symbolic pulse and lead phrase constraints before rendering."""
import math
def audit(duration, bpm, pulse_times, lead_spans, max_phrase=3.2, min_gap=.45, subdivision=2):
    if not all(math.isfinite(x) and x>0 for x in (duration,bpm,max_phrase,min_gap)) or subdivision not in (1,2,3,4):
        raise ValueError("invalid contract")
    step=60/bpm/subdivision
    times=sorted(pulse_times)
    if any(not math.isfinite(t) or not 0<=t<duration for t in times):
        raise ValueError("invalid pulse time")
    gaps=[b-a for a,b in zip([0]+times,times+[duration])]
    missing=sum(g>step*1.25 for g in gaps)
    spans=sorted(lead_spans)
    if any(not (0<=a<b<=duration) for a,b in spans):
        raise ValueError("invalid lead span")
    long=sum(b-a>max_phrase+1e-8 for a,b in spans)
    short=sum(c-b<min_gap-1e-8 for (a,b),(c,d) in zip(spans,spans[1:]))
    return {"pulse_gap_violations":missing,"long_phrase_violations":long,"short_rest_violations":short,"accepted":not(missing or long or short),"scope":"symbolic_schedule_only"}
