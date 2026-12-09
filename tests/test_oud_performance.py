import unittest
from core.oud_performance import plan
class OudTest(unittest.TestCase):
    def test_quarter_tone(self):
        r=plan([dict(pitch_cents=6050,start_beat=0,duration_beats=1)])
        self.assertEqual(r[0]["course"],5)
        self.assertAlmostEqual(r[0]["stop_mm"],17.08,places=1)
    def test_legato(self):
        r=plan([dict(pitch_cents=p,start_beat=i,duration_beats=1) for i,p in enumerate([6000,6100,6000])])
        self.assertEqual([e["articulation"] for e in r],["pluck","hammer_on","pull_off"])
    def test_overlap(self):
        with self.assertRaises(ValueError):
            plan([dict(pitch_cents=6000,start_beat=0,duration_beats=1)]*2)
