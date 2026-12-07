import unittest
import numpy as np
from integrations.melody_fallback import contour

class MelodyFallbackTests(unittest.TestCase):
    def test_known_pitch(self):
        sr=22050
        t=np.arange(sr*2)/sr
        for hz in (110,220,330):
            y=sum(np.sin(2*np.pi*hz*k*t)/k for k in range(1,5))
            r=contour(y)
            mask=r["active"] & (r["time"]>.2) & (r["time"]<1.8)
            self.assertGreater(mask.sum(),100)
            error=np.abs(1200*np.log2(r["hz"][mask]/hz))
            self.assertLessEqual(np.median(error),35)
            self.assertFalse(r["isolated"])
    def test_silence(self):
        self.assertFalse(contour(np.zeros(22050))["active"].any())
    def test_invalid(self):
        with self.assertRaises(ValueError):
            contour(np.zeros((22050,2)))
        with self.assertRaises(ValueError):
            contour(np.full(22050,np.nan))
