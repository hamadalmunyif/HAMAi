"""Deterministic selection; never promote unverified experiments."""
import math
WEIGHTS={"comfort":.25,"intonation":.20,"diction":.20,"pulse":.15,"expression":.10,"dialogue":.10}
def score(record):
    if record.get("listening_verified") is not True or record.get("pulse_verified") is not True:
        return None
    ratings=record.get("ratings",{})
    if set(ratings)!=set(WEIGHTS):
        return None
    if any(type(v) not in (int,float) or not math.isfinite(v) or not 0<=v<=5 for v in ratings.values()):
        return None
    return sum(ratings[k]*w for k,w in WEIGHTS.items())
def select(records,baseline_id):
    ids=[r["id"] for r in records]
    if len(set(ids))!=len(ids): raise ValueError("duplicate experiment")
    baseline=next((r for r in records if r["id"]==baseline_id),None)
    if baseline is None or score(baseline) is None: return {"status":"baseline_required"}
    comparable=[r for r in records if r.get("reference_hash") and r.get("reference_hash")==baseline.get("reference_hash") and r.get("protocol")==baseline.get("protocol") and r.get("protocol") and score(r) is not None]
    eligible=[r for r in comparable if r["ratings"]["comfort"]>=baseline["ratings"]["comfort"] and r["ratings"]["diction"]>=baseline["ratings"]["diction"] and score(r)>score(baseline)+.1]
    winner=max(eligible,key=lambda r:(score(r),r["id"])) if eligible else baseline
    return {"status":"candidate_for_review" if winner is not baseline else "retain_baseline","id":winner["id"],"score":score(winner)}
