import unittest
import numpy as np
from core.audio_engine import process, sculpt, sense
class AudioEngineTest(unittest.TestCase):
    def test_process(self):
        rate=16000
        x=.2*np.sin(2*np.pi*150*np.arange(rate)/rate)
        y,report=process(x,rate)
        self.assertEqual(y.shape,(rate,2))
        self.assertTrue(np.isfinite(y).all())
        self.assertLessEqual(np.max(abs(y)),10**(-1/20)+1e-9)
        self.assertAlmostEqual(report["after"]["spectral_peak_hz"],150,delta=5)
    def test_sculpt(self):
        rate=16000
        x=np.sin(2*np.pi*500*np.arange(rate)/rate)
        y=sculpt(x,rate,0,1,400,600,-40)
        self.assertLess(np.sqrt(np.mean(y[1000:-1000]**2)),.05)
