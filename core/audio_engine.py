"""Offline HAMAi audio tools. Arrays are samples x channels; no in-place edits."""
import numpy as np
from scipy import signal, ndimage

def audio(x, rate):
    x=np.asarray(x,dtype=np.float64)
    if x.ndim==1: x=x[:,None]
    if x.ndim!=2 or x.shape[1] not in (1,2) or len(x)<32 or not np.isfinite(x).all() or not 8000<=rate<=192000:
        raise ValueError("invalid audio")
    return x.copy()

def sense(x,rate):
    x=audio(x,rate); m=x.mean(axis=1)
    f,p=signal.welch(m,rate,nperseg=min(4096,len(m)))
    return {"duration":len(x)/rate,"rms_dbfs":float(20*np.log10(max(np.sqrt(np.mean(x*x)),1e-12))),"peak_dbfs":float(20*np.log10(max(np.max(abs(x)),1e-12))),"spectral_peak_hz":float(f[np.argmax(p)]),"channels":x.shape[1]}

def sculpt(x,rate,start,end,low,high,db):
    from .spectral_sculptor import spectral_gain
    x=audio(x,rate)
    return np.column_stack([spectral_gain(c,rate,start,end,low,high,db) for c in x.T])

def filter_band(x,rate,hz,kind):
    x=audio(x,rate)
    if kind not in ("highpass","lowpass") or not 0<hz<rate/2: raise ValueError("invalid filter")
    return signal.sosfilt(signal.butter(2,hz,fs=rate,btype=kind,output="sos"),x,axis=0)

def dynamics(x,rate,threshold_db=-18,ratio=3):
    x=audio(x,rate)
    if not 1<=ratio<=20 or not -80<=threshold_db<=0: raise ValueError("invalid dynamics")
    env=np.sqrt(ndimage.uniform_filter1d(np.mean(x*x,axis=1),max(1,int(rate*.03)),mode="nearest").clip(0))
    level=20*np.log10(np.maximum(env,1e-9))
    gain=10**(-np.maximum(level-threshold_db,0)*(1-1/ratio)/20)
    return x*gain[:,None]

def harmonics(x,rate,mix=.1):
    x=audio(x,rate)
    if not 0<=mix<=1: raise ValueError("invalid mix")
    return (1-mix)*x+mix*np.tanh(2*x)/2

def space(x,rate,bpm=100,mix=.15):
    x=audio(x,rate)
    if not 30<=bpm<=300 or not 0<=mix<=.5: raise ValueError("invalid space")
    if x.shape[1]==1: x=np.repeat(x,2,axis=1)
    y=x.copy()
    for fraction,weight,channel in ((.25,.6,0),(.5,.4,1),(1,.2,0)):
        d=round(rate*60/bpm*fraction)
        if d<len(x): y[d:,channel]+=mix*weight*x[:-d,1-channel]
    return y

def peak_protect(x,rate,ceiling_db=-1):
    x=audio(x,rate)
    if not -20<=ceiling_db<=0: raise ValueError("invalid ceiling")
    return x*min(1,10**(ceiling_db/20)/max(np.max(abs(x)),1e-12))

def process(x,rate,bpm=100):
    original=audio(x,rate)
    y=filter_band(original,rate,55,"highpass")
    y=dynamics(y,rate)
    y=harmonics(y,rate)
    y=space(y,rate,bpm)
    y=peak_protect(y,rate)
    return y,{"before":sense(original,rate),"after":sense(y,rate),"pitch_shift_cents":0,"mode":"offline"}
