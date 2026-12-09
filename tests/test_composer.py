import unittest
from core.composer import Brief,compose
from core.melodic_wheel import Note
class ComposerTest(unittest.TestCase):
    def test_constraints(self):
        results=compose([Note(59,1),Note(57,1),Note(55,1),Note(54,1),Note(52,1)])
        self.assertTrue(results)
        for r in results:
            self.assertAlmostEqual(sum(n["beats"] for n in r["notes"]),8)
            self.assertTrue(all(48<=n["midi"]<=60 for n in r["notes"]))
    def test_invalid(self):
        with self.assertRaises(ValueError): compose([Note(52,1)],Brief(bpm=0))
