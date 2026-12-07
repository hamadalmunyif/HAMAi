"""Local-first capability selection; no implicit downloads or uploads."""
import math

def select(task, candidates, private=True):
    for c in candidates:
        cost = c.get("cost")
        if (c.get("task")==task and c.get("tested") is True
            and c.get("license_reviewed") is True
            and type(cost) in (int,float) and math.isfinite(cost) and cost==0
            and c.get("available") is True
            and (not private or c.get("local") is True)):
            return {"status":"ready","engine":c["id"]}
    return {"status":"blocked","engine":None}

def plan_voice(cents=-300, gain_db=-4):
    if any(type(v) not in (int,float) or not math.isfinite(v) for v in (cents,gain_db)):
        raise ValueError("invalid expression")
    if not -700<=cents<=0 or not -18<=gain_db<=0:
        raise ValueError("expression outside bounds")
    return {"pitch_shift_cents":cents,"gain_db":gain_db,
            "preserve_formants":True,"preserve_timeline":True,
            "requires_isolated_vocal":True,"status":"planned"}
