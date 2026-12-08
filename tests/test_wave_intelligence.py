import unittest
from core.wave_intelligence import hz, wave_metrics, enrich, family_for, FAMILIES

class WaveTests(unittest.TestCase):
    def test_frequency(self):
        self.assertAlmostEqual(hz(6900),440)
        self.assertAlmostEqual(wave_metrics(6900,2)["cycles"],880)
    def test_families(self):
        for family,names in FAMILIES.items():
            for name in names:
                self.assertEqual(family_for(name),family)
    def test_enrich(self):
        doc={"schema":1,"sample_rate":48000,"duration_samples":48000,
             "tracks":[{"id":"lead","notes":[{"start":0,"end":48000,"pitch_cents":6900}]}]}
        out=enrich(doc,{"lead":"oud"})
        self.assertEqual(out["tracks"][0]["notes"][0]["wave"]["reference_hz"],440)
        self.assertNotIn("wave",doc["tracks"][0]["notes"][0])
        with self.assertRaises(ValueError):
            enrich(doc,{"lead":"unknown"})
