"""Aggregate session summaries without storing private recordings."""
import math
from statistics import median
def aggregate(sessions):
    if not sessions:
        raise ValueError("sessions required")
    rows=[]
    for s in sessions:
        p=s["f0_percentiles_hz"]
        if len(p)!=3 or not all(math.isfinite(x) and x>0 for x in p) or list(p)!=sorted(p):
            raise ValueError("invalid percentiles")
        if s["periodic_frames"]<100:
            continue
        rows.append(p)
    if not rows:
        raise ValueError("insufficient periodic frames")
    return {"session_count":len(rows),"central_hz":[median(r[i] for r in rows) for i in range(3)],"status":"heuristic_reference_not_vocal_range","breath_verified":False,"maqam_verified":False}
