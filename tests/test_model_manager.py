import hashlib
import tempfile
import unittest
from pathlib import Path
from integrations.model_manager import verify_model

class ModelTests(unittest.TestCase):
    def test_gates(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            (root/"model.bin").write_bytes(b"test")
            record=dict(id="test",revision="1",source="fixture",sha256=hashlib.sha256(b"test").hexdigest(),license="fixture",license_reviewed=True,file="model.bin",cost=0)
            self.assertTrue(verify_model(root,record)["ready"])
            for patch in ({"cost":1},{"license_reviewed":False},{"sha256":"0"*64},{"file":"../outside"},{"file":"missing"}):
                self.assertFalse(verify_model(root,{**record,**patch})["ready"])
            self.assertFalse(verify_model(root,{})["ready"])

if __name__=="__main__":
    unittest.main()
