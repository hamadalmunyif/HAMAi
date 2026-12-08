import unittest,tempfile
from pathlib import Path
import numpy as np
import soundfile as sf
from core.voice_profile import analyze
class VoiceProfileTest(unittest.TestCase):
    def test_known_pitch(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"tone.wav"
            t=np.arange(44100)/22050
            sf.write(p,.2*np.sin(2*np.pi*110*t),22050)
            r=analyze(p)
            self.assertAlmostEqual(r["midi_percentiles"][1],45,delta=.5)
    def test_silence(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"silence.wav"
            sf.write(p,np.zeros(22050),22050)
            with self.assertRaises(ValueError): analyze(p)
