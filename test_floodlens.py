import math
import unittest
from floodlens import assess_zone, compare
class FloodLensTests(unittest.TestCase):
    def scenario(self, **overrides):
        return dict({"name":"Example","rainfall_mm_h":36,"area_hectares":10,
                     "runoff_coefficient":0.5,"drain_capacity_m3_s":1,
                     "blockage_fraction":0},**overrides)
    def test_known_answer(self):
        self.assertEqual(assess_zone(self.scenario())["estimated_peak_m3_s"],0.5)
    def test_blockage(self):
        r=assess_zone(self.scenario(blockage_fraction=0.75))
        self.assertEqual(r["estimated_excess_m3_s"],0.25)
        self.assertTrue(r["exceeds_assumed_capacity"])
    def test_zero_rain(self):
        self.assertEqual(assess_zone(self.scenario(rainfall_mm_h=0))["estimated_peak_m3_s"],0)
    def test_capacity_equal(self):
        self.assertFalse(assess_zone(self.scenario(drain_capacity_m3_s=0.5))["exceeds_assumed_capacity"])
    def test_invalid(self):
        for v in (-1,1.1,True,math.nan,math.inf,"0.5"):
            with self.subTest(value=v),self.assertRaises(ValueError):
                assess_zone(self.scenario(runoff_coefficient=v))
    def test_duplicates(self):
        with self.assertRaises(ValueError): compare([self.scenario(),self.scenario()])
    def test_compare(self):
        r=compare([self.scenario(), self.scenario(name="Less pavement",runoff_coefficient=.2)])
        self.assertLess(r["scenarios"][1]["estimated_peak_m3_s"],r["scenarios"][0]["estimated_peak_m3_s"])
if __name__=="__main__": unittest.main()
