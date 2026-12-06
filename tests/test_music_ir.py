import unittest
from copy import deepcopy
from core.music_ir import validate

class MusicIRTests(unittest.TestCase):
    def test_validation(self):
        doc={"schema":1,"sample_rate":44100,"duration_samples":44100,"tracks":[{"id":"oud","notes":[{"start":0,"end":22050,"pitch_cents":6250}]}]}
        self.assertEqual(validate(doc),doc)
        for patch in ({"end":44101},{"start":-1},{"pitch_cents":float("nan")}):
            bad=deepcopy(doc)
            bad["tracks"][0]["notes"][0].update(patch)
            with self.assertRaises(ValueError):
                validate(bad)
