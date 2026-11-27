import unittest
from modules.deadlock import banker_safety
class DeadlockTests(unittest.TestCase):
    def test_safe_state(self):
        r=banker_safety([3,3],[[1,0],[0,1]],[[2,1],[1,2]])
        self.assertTrue(r["safe"])
    def test_unsafe_state(self):
        r=banker_safety([0,0],[[1,0],[0,1]],[[2,0],[0,2]])
        self.assertFalse(r["safe"])
