import unittest
from core.voice_tuning import pitch_at, voice_frequencies, scala_edo

class VoiceTuningTests(unittest.TestCase):
    def test_independent(self):
        curves={"oud":[(0,0),(2,50)],"piano":[(0,0),(2,0)]}
        f=voice_frequencies(curves,1)
        self.assertAlmostEqual(f["oud"],440*2**(25/1200))
        self.assertEqual(f["piano"],440)
    def test_scala(self):
        for n in (53,106,192,1200,12000):
            lines=scala_edo(n).splitlines()
            self.assertEqual(int(lines[2]),n)
            self.assertEqual(len(lines),n+3)
            self.assertEqual(float(lines[-1]),1200)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            pitch_at([(1,0),(0,1)],0)
