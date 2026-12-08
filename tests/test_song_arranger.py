import unittest
from core.song_arranger import arrange
class ArrangerTest(unittest.TestCase):
    def test_pulse(self):
        r=arrange([{"role":"lead","text":"أتخيلك مثل الفضا"},{"role":"choir","text":"وانتي بيادر"}])
        z=[e["beat"] for e in r["events"] if e["track"]=="zir"]
        self.assertEqual(z,[i/2 for i in range(40)])
        self.assertEqual(len([e for e in r["events"] if 10<=e["beat"]<12 and "midi" in e]),10)
        self.assertEqual(r["vocal_status"],"guide_only")
