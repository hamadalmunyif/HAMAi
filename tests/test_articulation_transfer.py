import unittest
from core.articulation_transfer import Note, transfer, PROFILES

class TransferTests(unittest.TestCase):
    def test_shared_pitch_and_bounds(self):
        source=[Note(0,1,-350,.8),Note(1,2,0,.6)]
        for target in PROFILES:
            result=transfer(source,target,tremolo=True)
            self.assertGreater(len(result),2)
            for n in result:
                parent=source[0] if n.start<1 else source[1]
                self.assertEqual(n.cents,parent.cents)
                self.assertLessEqual(n.end,parent.end)
                self.assertGreater(n.end,n.start)
                self.assertGreater(n.velocity,0)
    def test_explicit_equal_temperament(self):
        self.assertEqual(transfer([Note(0,1,350,.8)],"piano","12tet")[0].cents,400)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            transfer([Note(1,0,0,.8)],"piano")
