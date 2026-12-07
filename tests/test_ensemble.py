import unittest
from core.ensemble import arrange, WIND_KEYS
from core.string_performance import PROFILES

class EnsembleTests(unittest.TestCase):
    def test_clock_and_leaders(self):
        for bpm in (44,48,52,66,92):
            notes=arrange(bpm=bpm)
            tick=30/bpm
            pulse=[n for n in notes if n.drum]
            self.assertEqual(len(pulse),128)
            for i,n in enumerate(pulse):
                self.assertAlmostEqual(n.start,i*tick)
            for i,name in enumerate(("oud","rababa","ney","qanun")):
                lead=[n for n in notes if not n.drum and i*32*tick-1e-8<=n.start<(i+1)*32*tick-1e-8 and n.track not in ("piano","electric_bass")]
                self.assertTrue(lead)
                self.assertEqual({n.track for n in lead},{name})
                self.assertEqual(lead[-1].pitch%12,50%12)
            for n in notes:
                self.assertTrue(0<=n.start<n.end<=128*tick+1e-8)
                self.assertTrue(1<=n.velocity<=127)
    def test_profiles(self):
        for name,(program,lo,hi,gate,attacks) in {**PROFILES,**WIND_KEYS}.items():
            with self.subTest(name=name):
                notes=arrange(bars=4,leaders=(name,))
                lead=[n for n in notes if n.track==name]
                self.assertTrue(lead)
                self.assertTrue(all(lo<=n.pitch<=hi and n.program==program for n in lead))
    def test_invalid(self):
        for kwargs in ({"bpm":0},{"leaders":()},{"leaders":("unknown",)}):
            with self.assertRaises(ValueError):
                arrange(**kwargs)
