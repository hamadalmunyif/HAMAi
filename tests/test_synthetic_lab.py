import io
import struct
import tempfile
import unittest
import wave
from core.synthetic_lab import fixture
from core.artifacts import put, read

def samples(data):
    with wave.open(io.BytesIO(data)) as w:
        assert w.getnchannels()==2 and w.getsampwidth()==2
        return tuple(x[0] for x in struct.iter_unpack("<h",w.readframes(w.getnframes())))

class SyntheticTests(unittest.TestCase):
    def test_replace_loop(self):
        f=fixture(1,16000)
        self.assertEqual(f,fixture(1,16000))
        s={k:samples(v) for k,v in f.items()}
        self.assertEqual(len(s["mix"]),32000)
        self.assertEqual(s["mix"],tuple(a+b for a,b in zip(s["target"],s["residual"])))
        self.assertEqual(s["edited"],tuple(a+b for a,b in zip(s["replacement"],s["residual"])))
        self.assertNotEqual(s["mix"],s["edited"])
        with tempfile.TemporaryDirectory() as root:
            a=put(root,f["mix"],"synthetic")
            b=put(root,f["edited"],"reference-replacement",[a["sha256"]])
            self.assertEqual(read(root,a["sha256"]),f["mix"])
            self.assertEqual(read(root,b["sha256"]),f["edited"])
