import unittest
from core.instrument_transform import TransformPlan

class TransformTests(unittest.TestCase):
    def test_strings_to_keys(self):
        r=TransformPlan("violin",("piano",)).requirements()
        self.assertTrue(r["microtonal_renderer"])
        self.assertFalse(r["ready"])
    def test_percussion(self):
        self.assertFalse(TransformPlan("zir",("bongos",)).requirements()["extract_pitch_contour"])
    def test_hybrid(self):
        self.assertTrue(TransformPlan("oud",("ney","piano"),"hybrid").requirements()["explicit_arrangement_change"])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            TransformPlan("oud",("piano",),"morph")
