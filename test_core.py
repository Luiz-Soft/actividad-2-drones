import unittest
from core import *
class Tests(unittest.TestCase):
 def test_visibility(self):
  p=generate(10)['polygons'];self.assertFalse(visible([30,40],[50,40],p));self.assertTrue(visible([0,0],[10,10],p));self.assertFalse(visible([30,35],[50,35],p))
 def test_archive(self):
  f=[];insert(f,(2,2,2),[1]);insert(f,(1,1,1),[2]);self.assertEqual(f,[((1,1,1),(2,))])
 def test_routes(self):
  from geo_heuristic import solve
  for n in (10,15,20,25):
   ctx=prepare(generate(n));f,_=solve(n,ctx,0);self.assertTrue(f)
   for v,p in f:self.assertEqual(set(p),set(range(1,n+1)));self.assertEqual(len(p),n);self.assertEqual(evaluate(p,ctx),v)
if __name__=='__main__':unittest.main()
