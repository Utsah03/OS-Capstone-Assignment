import unittest
from modules.memory import allocate
class MemoryTests(unittest.TestCase):
    def test_first_fit(self):
        r=allocate([100,500,200],[212],"FIRST")
        self.assertEqual(r["results"][0]["block"],2)
    def test_unallocated(self):
        r=allocate([20],[50],"BEST")
        self.assertIsNone(r["results"][0]["block"])
    def test_fit_strategy(self):
        blocks=[100,300,200]
        self.assertEqual(allocate(blocks,[150],"BEST")["results"][0]["block"],3)
