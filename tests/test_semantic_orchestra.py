import unittest
from core.semantic_orchestra import compose_scenes, YA_HALABIK, Scene
from core.ensemble import arrange

class SemanticTests(unittest.TestCase):
    def test_scenes(self):
        for bpm in (48,52,92):
            notes=compose_scenes(bpm=bpm)
            base=arrange(bpm=bpm,leaders=tuple(s.leader for s in YA_HALABIK))
            self.assertEqual([n for n in notes if n.drum],[n for n in base if n.drum])
            self.assertEqual(len(notes),len(base))
            block=960/bpm
            for i,s in enumerate(YA_HALABIK):
                lead=[n for n in notes if not n.drum and n.track not in ("piano","electric_bass") and i*block-1e-8<=n.start<(i+1)*block-1e-8]
                self.assertTrue(lead)
                self.assertEqual({n.track for n in lead},{s.leader})
            for a,b in zip(notes,base):
                self.assertEqual((a.track,a.start,a.end,a.pitch),(b.track,b.start,b.end,b.pitch))
                self.assertTrue(1<=a.velocity<=b.velocity)
                if not a.drum:
                    scene=YA_HALABIK[min(3,int((a.start+1e-8)/block))]
                    self.assertEqual(a.velocity,max(1,round(b.velocity*scene.intensity)))
    def test_invalid(self):
        for scenes in ((),(Scene("","welcome","oud",1),),(Scene("test","welcome","oud",0),)):
            with self.assertRaises(ValueError):
                compose_scenes(scenes)
