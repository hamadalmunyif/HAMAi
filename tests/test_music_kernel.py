import unittest
from core.music_kernel import select, plan_voice

class KernelTests(unittest.TestCase):
    def test_routing(self):
        c=dict(id="local",task="vocal",tested=True,license_reviewed=True,cost=0,available=True,local=True)
        self.assertEqual(select("vocal",[c])["engine"],"local")
        for change in (dict(local=False),dict(cost=True),dict(cost=1),dict(tested=False),dict(license_reviewed=False),dict(available=False)):
            self.assertEqual(select("vocal",[{**c,**change}])["status"],"blocked")
    def test_voice(self):
        self.assertEqual(plan_voice()["status"],"planned")
        self.assertTrue(plan_voice()["requires_isolated_vocal"])
        for v in (float("nan"),-800,True):
            with self.assertRaises(ValueError):
                plan_voice(v)
