import unittest
from core.stereo_lab import estimate

class StereoTests(unittest.TestCase):
    def test_reconstruction(self):
        l,r=[2.,4.],[4.,2.]
        for mode in ("dual_mono","mid_only","mid_side"):
            t,res=estimate(l,r,lambda x:[v/2 for v in x],mode)
            for original,a,b in zip((l,r),t,res):
                self.assertEqual(original,[x+y for x,y in zip(a,b)])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            estimate([1.],[2.],lambda x:[],"dual_mono")
