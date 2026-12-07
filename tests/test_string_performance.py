import unittest
from core.string_performance import PROFILES, perform
from core.phrase_variation import develop

class PerformanceTests(unittest.TestCase):
    def test_all_profiles(self):
        for name,(program,lo,hi,gate,attacks) in PROFILES.items():
            for mode in ("solo","accompaniment"):
                for bpm in (48,92,128,192):
                    with self.subTest(name=name,mode=mode,bpm=bpm):
                        notes=perform(name,mode,bpm)
                        self.assertTrue(notes)
                        self.assertEqual(notes,perform(name,mode,bpm))
                        for n in notes:
                            self.assertTrue(0<=n.start<n.end<=128*30/bpm+1e-9)
                            self.assertTrue(lo<=n.pitch<=hi)
                            self.assertTrue(1<=n.velocity<=127)
                            self.assertEqual(n.program,program)
    def test_cadence_and_pulse(self):
        events=develop()
        self.assertEqual([e.tick for e in events if e.role=="pulse"],list(range(128)))
        for bar in (3,7,11,15):
            notes=[e for e in events if e.role=="answer" and e.tick//8==bar]
            self.assertEqual(notes[-1].pitch,50)
            self.assertEqual(notes[-1].tick+notes[-1].duration,(bar+1)*8)
