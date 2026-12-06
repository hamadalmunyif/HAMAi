import unittest
from core.synthetic_lab import fixture
from core.audio_evidence import compare

class EvidenceTests(unittest.TestCase):
    def test_reference(self):
        f=fixture(1,16000)
        good=compare(f["mix"],f["target"],f["residual"],f["target"])
        self.assertTrue(good["exact_target"])
        self.assertTrue(good["exact_reconstruction"])
        wrong=compare(f["mix"],f["residual"],f["target"],f["target"])
        self.assertTrue(wrong["exact_reconstruction"])
        self.assertFalse(wrong["exact_target"])
