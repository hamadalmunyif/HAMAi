"""Local vocal editing primitives; generated vocals must come from an authorized backend."""
import numpy as np
def splice(original, generated, rate, start, end, crossfade_ms=25):
    x=np.asarray(original,dtype=float)
    y=np.asarray(generated,dtype=float)
    if x.ndim!=1 or y.ndim!=1 or not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError("finite mono signals required")
    if not 8000<=rate<=192000 or not 0<=start<=end<=len(x) or not 0<=crossfade_ms<=100:
        raise ValueError("invalid edit")
    if not len(y): raise ValueError("empty generated vocal")
    n=min(round(rate*crossfade_ms/1000),start,len(x)-end,len(y)//2)
    if not n: return np.concatenate((x[:start],y,x[end:]))
    a=np.linspace(0,1,n)
    return np.concatenate((x[:start-n],x[start-n:start]*(1-a)+y[:n]*a,y[n:-n],y[-n:]*(1-a)+x[end:end+n]*a,x[end+n:]))
def generation_request(text, reference_id, consent, target_notes, dialect="Najdi-Qassimi"):
    if consent is not True or not text.strip() or not reference_id:
        raise ValueError("authorized voice reference and text required")
    return {"lyrics":text,"reference_id":reference_id,"dialect":dialect,
            "target_notes":target_notes,"preserve_register":True,
            "status":"requires_singing_synthesis_backend"}
