import sys
import tempfile
import unittest
from pathlib import Path
from tools.seed_vc_adapter import convert

class SeedAdapterTest(unittest.TestCase):
    def test_adapter_contract(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            (p/"inference.py").write_text("import sys, pathlib, wave\nassert sys.argv[sys.argv.index('--f0-condition')+1]=='True'\nassert sys.argv[sys.argv.index('--auto-f0-adjust')+1]=='False'\nout=pathlib.Path(sys.argv[sys.argv.index('--output')+1])/'vc_test.wav'\nwith wave.open(str(out),'wb') as w:\n w.setparams((1,2,16000,0,'NONE','not compressed')); w.writeframes(b'\\x00\\x00'*1600)\n")
            source=p/"source.wav"; source.touch()
            ref=p/"ref.wav"; ref.touch()
            out=p/"out.wav"
            with self.assertRaises(ValueError):
                convert(p,sys.executable,source,ref,out)
            self.assertEqual(convert(p,sys.executable,source,ref,out,True),out)
            self.assertGreater(out.stat().st_size,44)
            with self.assertRaises(FileExistsError):
                convert(p,sys.executable,source,ref,out,True)
if __name__=="__main__":
    unittest.main()
