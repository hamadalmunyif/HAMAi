import tempfile
import unittest
from pathlib import Path
from core.maestro_learning import study

class MaestroTest(unittest.TestCase):
    def test_score(self):
        from music21 import stream, note, articulations, dynamics
        s=stream.Score()
        p=stream.Part()
        p.partName="Violin"
        p.append(dynamics.Dynamic("p"))
        n=note.Note("D4",quarterLength=1)
        n.articulations.append(articulations.Staccato())
        p.append(n)
        p.append(note.Note("F4",quarterLength=2))
        s.append(p)
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"score.musicxml"
            s.write("musicxml",fp=str(f))
            result=study(f)
            self.assertEqual(result["parts"][0]["events"],2)
            self.assertEqual(result["parts"][0]["articulations"]["Staccato"],1)
            self.assertEqual(result["parts"][0]["pitch_range"],[62,65])
            self.assertEqual(result["duration_beats"],3)
