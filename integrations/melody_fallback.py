"""Experimental predominant pitch candidate; not vocal isolation."""
import numpy as np
from scipy.signal import stft, medfilt
from scipy.ndimage import median_filter

def contour(y, sr=22050):
    y=np.asarray(y,dtype=float)
    if y.ndim!=1 or len(y)<2048 or not np.isfinite(y).all() or sr!=22050:
        raise ValueError("finite mono audio at 22050 Hz required")
    _,t,z=stft(y,sr,nperseg=2048,noverlap=1828,nfft=8192)
    a=np.abs(z)
    h=median_filter(a,size=(1,9))**2
    p=median_filter(a,size=(17,1))**2
    a*=h/(h+p+1e-12)
    f=110*2**(np.arange(-96,193)/96)
    score=np.zeros((len(f),len(t)))
    for k in range(1,7):
        score+=a[np.rint(f*k*8192/sr).astype(int)]/k**.65
    ix=medfilt(score.argmax(axis=0),5)
    strength=score[ix,np.arange(len(t))]
    return {"time":t,"hz":f[ix],"active":strength>max(strength.max()*.07,1e-8),
            "method":"spectral_candidate","isolated":False,"requires_audition":True}
