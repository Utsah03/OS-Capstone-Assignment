import unittest
from modules.scheduler import schedule
class SchedulerTests(unittest.TestCase):
    def setUp(self):
        self.p=[{"pid":"P1","arrival":0,"burst":5,"priority":2},
                {"pid":"P2","arrival":1,"burst":3,"priority":1}]
    def test_fcfs_waiting(self):
        r=schedule(self.p,"FCFS")
        self.assertEqual([x["waiting"] for x in r["rows"]],[0,4])
    def test_sjf_order(self):
        r=schedule(self.p,"SJF")
        self.assertEqual(r["timeline"][0][0],"P1") # only P1 available at t=0
    def test_round_robin_finishes(self):
        r=schedule(self.p,"RR",2)
        self.assertEqual(len(r["rows"]),2)
        self.assertTrue(all(x["completion"]>0 for x in r["rows"]))
    def test_invalid_burst(self):
        with self.assertRaises(ValueError):
            schedule([{"pid":"P1","arrival":0,"burst":0,"priority":1}])
