import unittest
from core.digital_instruments import render,PATCHES

class DigitalTests(unittest.TestCase):
    def test_patches(self):
        for patch in PATCHES:
            a=render(patch,50,.1,16000)
            self.assertEqual(len(a),1600)
            self.assertEqual(a,render(patch,50,.1,16000))
            self.assertLessEqual(max(map(abs,a)),.7)
            self.assertNotEqual(a,render(patch,0,.1,16000))
    def test_invalid(self):
        with self.assertRaises(ValueError):
            render("sub_bass",float("nan"),1)
