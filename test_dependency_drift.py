import unittest
from dependency_drift import inspect
class T(unittest.TestCase):
 def test_states(self):
  r=inspect(['numpy>=1.24','scipy<2','pandas'],{'numpy':'1.26.4','scipy':'2.0','other':'1'})
  self.assertEqual([x['state'] for x in r],['satisfied','version_mismatch','missing'])
 def test_invalid_requirement(self):
  with self.assertRaises(Exception): inspect(['bad >>>'])
if __name__=='__main__':unittest.main()
