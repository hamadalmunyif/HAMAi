import unittest
from core.transcript_alignment import compare
class TranscriptTest(unittest.TestCase):
    def test_dialect_error(self):
        self.assertEqual(compare("عهدٍ","بعدٍ")[0]["operation"],"replace")
    def test_diacritics(self):
        self.assertEqual(compare("عهدٍ","عهد")[0]["operation"],"equal")
