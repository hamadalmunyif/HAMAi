import unittest
import numpy as np

class ReferenceBenchmark(unittest.TestCase):
    def test_quartertone(self):
        rate=48000
        target=440*2**((62.5-69)/12)
        x=np.sin(2*np.pi*target*np.arange(rate)/rate)
        z=np.flatnonzero((x[:-1]<0)&(x[1:]>=0))
        q=z-x[z]/(x[z+1]-x[z])
        measured=rate/np.mean(np.diff(q))
        self.assertLess(abs(1200*np.log2(measured/target)),5)
    def test_grid(self):
        exact=np.arange(32)*60/132*48000
        self.assertLessEqual(np.max(abs(np.round(exact)-exact)),.5)
    def test_reference_sum(self):
        t=np.arange(48000)/48000
        a=np.stack([.01*np.sin(2*np.pi*(100+i*5)*t) for i in range(52)])
        mix=a.sum(axis=0,dtype=np.float64)
        self.assertLess(np.max(abs(mix)),1)
        self.assertLess(np.max(abs(mix+(-a).sum(axis=0,dtype=np.float64))),1e-12)

if __name__=="__main__":
    unittest.main()
