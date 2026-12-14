import unittest
from boq import average_end_area, prismoidal, item_total, boq_total, to_csv
class T(unittest.TestCase):
 def test_earthwork(self): self.assertEqual(average_end_area(120,95,25),2687.5)
 def test_prismoidal(self): self.assertAlmostEqual(prismoidal(100,90,80,30),2700)
 def test_waste(self): self.assertEqual(item_total(50,120,5),6300)
 def test_total_csv(self):
  items=[{'item':'Excavation','unit':'m3','quantity':100,'rate':10}]
  self.assertEqual(boq_total(items),1000); self.assertIn('Excavation',to_csv(items))
if __name__=='__main__': unittest.main()
