"""Reference-only PCM metrics. No claim of blind source separation."""
import math
import io
import wave
import struct

def pcm(data):
    with wave.open(io.BytesIO(data)) as w:
        if w.getsampwidth()!=2 or w.getcomptype()!="NONE":
            raise ValueError("PCM16 required")
        shape=(w.getframerate(),w.getnchannels(),w.getnframes())
        values=tuple(x[0] for x in struct.iter_unpack("<h",w.readframes(w.getnframes())))
    if not values or len(values)!=shape[1]*shape[2]:
        raise ValueError("invalid PCM length")
    return shape,values

def compare(mix,target,residual,reference_target):
    decoded=[pcm(x) for x in (mix,target,residual,reference_target)]
    if any(x[0]!=decoded[0][0] for x in decoded):
        raise ValueError("timeline mismatch")
    m,t,r,g=[x[1] for x in decoded]
    energy=sum(x*x for x in g)
    if not energy:
        raise ValueError("silent reference")
    error=sum((a-b)**2 for a,b in zip(t,g))
    null=max(abs(a-b-c) for a,b,c in zip(m,t,r))
    return {"reference_error_energy_ratio":error/energy,
            "reconstruction_peak_lsb":null,
            "reference_snr_db":10*math.log10(energy/error) if error else None,
            "exact_target":error==0,
            "exact_reconstruction":null==0,
            "clipping_risk":any(abs(x)>=32767 for seq in (m,t,r) for x in seq)}
