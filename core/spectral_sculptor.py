"""Offline spectral editing. Optional dependencies are imported lazily."""
import math
def spectral_gain(audio, rate, start, end, low, high, gain_db):
    import numpy as np
    from scipy.signal import stft, istft
    x=np.asarray(audio,dtype=float)
    if x.ndim!=1 or len(x)<32 or not np.isfinite(x).all():
        raise ValueError("finite mono audio required")
    if not all(map(math.isfinite,[rate,start,end,low,high,gain_db])) or not (0<=start<end<=len(x)/rate and 0<=low<high<=rate/2 and -80<=gain_db<=12):
        raise ValueError("invalid edit bounds")
    n=min(1024,len(x))
    f,t,z=stft(x,fs=rate,nperseg=n,noverlap=n//2)
    mask=(f[:,None]>=low)&(f[:,None]<=high)&(t[None,:]>=start)&(t[None,:]<=end)
    z[mask]*=10**(gain_db/20)
    _,y=istft(z,fs=rate,nperseg=n,noverlap=n//2)
    return y[:len(x)]
def analyze_world(audio, rate):
    import numpy as np
    import pyworld
    x=np.ascontiguousarray(audio,dtype=np.float64)
    if x.ndim!=1 or rate<16000 or not np.isfinite(x).all():
        raise ValueError("finite mono audio at >=16 kHz required")
    f0,t=pyworld.harvest(x,rate)
    sp=pyworld.cheaptrick(x,f0,t,rate)
    ap=pyworld.d4c(x,f0,t,rate)
    return {"f0":f0,"time":t,"spectral_envelope":sp,"aperiodicity":ap,"sample_rate":rate}
def synthesize_world(features):
    import pyworld
    return pyworld.synthesize(features["f0"],features["spectral_envelope"],features["aperiodicity"],features["sample_rate"])
