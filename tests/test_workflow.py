import unittest
from core.workflow import execute

class WorkflowTests(unittest.TestCase):
    def test_pipeline(self):
        steps=[{"operation":"add"},{"operation":"double"}]
        result=execute(steps,{"add":lambda x:x+1,"double":lambda x:x*2},3)
        self.assertEqual(result["output"],8)
        self.assertEqual(len(result["receipts"]),2)
    def test_blocked(self):
        self.assertEqual(execute([{"operation":"missing"}],{},0)["status"],"blocked")
    def test_failure(self):
        def fail(x):
            raise RuntimeError()
        result=execute([{"operation":"fail"},{"operation":"next"}],{"fail":fail,"next":lambda x:self.fail("must not run")},0)
        self.assertEqual(result["status"],"failed")
        self.assertEqual(len(result["receipts"]),1)
