import unittest
from types import SimpleNamespace
from integrations.hub_adapter import preflight

class HubTests(unittest.TestCase):
    def test_metadata(self):
        rev="a"*40
        api=SimpleNamespace(model_info=lambda *a,**kw: SimpleNamespace(sha=rev,gated=False,siblings=[SimpleNamespace(rfilename="model.bin",size=10)]))
        self.assertFalse(preflight({"id":"a/b","revision":rev},api)["ready"])
        with self.assertRaises(ValueError):
            preflight({"id":"a/b","revision":"main"},api)
        with self.assertRaises(ValueError):
            preflight({"id":"a/b","revision":"b"*40},api)
