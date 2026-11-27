import unittest
from modules.disk import disk_schedule
class DiskTests(unittest.TestCase):
    def test_fcfs_movement(self):
        r=disk_schedule([10,20],5,100,"FCFS")
        self.assertEqual(r["total_movement"],15)
    def test_sstf(self):
        r=disk_schedule([10,90,20],15,100,"SSTF")
        self.assertEqual(r["order"],[10,20,90])
    def test_invalid_request(self):
        with self.assertRaises(ValueError):
            disk_schedule([100],5,100,"FCFS")
