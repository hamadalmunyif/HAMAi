import unittest
from core.digital_score import render_score

class ScoreTests(unittest.TestCase):
    def test_timing(self):
        event={"start_sample":160,"end_sample":1760,"patch":"najdi_pluck","pitch_cents":50}
        x=render_score([event],2000,16000)
        self.assertEqual(len(x),2000)
        self.assertFalse(any(x[:160]))
        self.assertTrue(any(x[160:1760]))
        self.assertFalse(any(x[1760:]))
    def test_bounds(self):
        with self.assertRaises(ValueError):
            render_score([{"start_sample":0,"end_sample":2001}],2000,16000)
