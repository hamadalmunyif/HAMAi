import unittest
from core.studio_pipeline import build
class StudioTest(unittest.TestCase):
    def test_bridge(self):
        doc=build([{"role":"lead","text":"بيادر"}],66)
        tracks={t["id"]:t for t in doc["tracks"]}
        self.assertEqual(len(tracks["zir"]["cues"]),24)
        self.assertEqual(tracks["lead"]["cues"][0]["text"],"بيادر")
        self.assertEqual(doc["vocal_status"],"guide_only")
