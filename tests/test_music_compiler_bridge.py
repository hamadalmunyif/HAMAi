import unittest
from core.music_dna import MusicDNA
from core.music_compiler import compile_music
from core.runtime_bridge import run

class CompilerBridgeTests(unittest.TestCase):
    def test_pipeline(self):
        tasks=["group-separation","voice-analysis","voice-expression","arrangement","verification"]
        candidates=[dict(id=t,task=t,tested=True,license_reviewed=True,cost=0,available=True,local=True) for t in tasks]
        plan=compile_music(MusicDNA(),candidates)
        self.assertEqual(plan["status"],"planned")
        adapters={(t,t):lambda x:x+1 for t in tasks}
        result=run(plan,adapters,0)
        self.assertEqual(result["status"],"awaiting_review")
        self.assertEqual(result["output"],5)
        self.assertEqual(run(plan,{},0)["status"],"blocked")
        self.assertEqual(compile_music(MusicDNA(),candidates,transpose_cents=-300)["status"],"blocked")
    def test_dna(self):
        with self.assertRaises(ValueError):
            MusicDNA(bpm=True)
        self.assertEqual(MusicDNA().export()["kind"],"artistic_preferences")
