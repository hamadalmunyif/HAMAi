"""Music IR v1: sample-index timing and continuous pitch in cents."""
import math

def validate(doc):
    if doc.get("schema") != 1:
        raise ValueError("unsupported schema")
    rate=doc["sample_rate"]
    length=doc["duration_samples"]
    if type(rate) is not int or rate<=0 or type(length) is not int or length<=0:
        raise ValueError("invalid timeline")
    seen=set()
    for track in doc["tracks"]:
        ident=track["id"]
        if not isinstance(ident,str) or not ident or ident in seen:
            raise ValueError("invalid track id")
        seen.add(ident)
        for event in track.get("notes",[]):
            start,end=event["start"],event["end"]
            if type(start) is not int or type(end) is not int or not 0<=start<end<=length:
                raise ValueError("invalid note timing")
            pitch=event["pitch_cents"]
            if type(pitch) not in (int,float) or not math.isfinite(pitch):
                raise ValueError("invalid pitch")
    return doc
