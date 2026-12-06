import tempfile
import unittest
from pathlib import Path
from core.artifacts import put, read

class ArtifactTests(unittest.TestCase):
    def test_lineage(self):
        with tempfile.TemporaryDirectory() as root:
            a=put(root,b"original","import")
            b=put(root,b"derived","render",[a["sha256"]])
            self.assertEqual(read(root,a["sha256"]),b"original")
            self.assertEqual(b["parents"],[a["sha256"]])
            self.assertEqual(put(root,b"original","import"),a)
            self.assertNotEqual(put(root,b"original","other")["receipt_id"],a["receipt_id"])
            with self.assertRaises(ValueError):
                read(root,"../bad")
            (Path(root)/a["sha256"]).write_bytes(b"corrupt")
            with self.assertRaises(ValueError):
                read(root,a["sha256"])
