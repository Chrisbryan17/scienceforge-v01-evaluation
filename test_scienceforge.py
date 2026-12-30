import unittest
import numpy as np
from scienceforge import *
class Tests(unittest.TestCase):
 def test_probabilities(self):
  for a in ACTIONS:
   o, L = likelihood(a)
   self.assertTrue(np.all(L.sum(axis=1)==sum(NOISE[a.mode])))
   self.assertTrue(np.all(L>=0))
 def test_posterior_exclusion(self):
  w=prior(); a=ACTIONS[0]
  _,l=likelihood(a); y=int(l.argmax(axis=1)[0]+likelihood(a)[0][0])
  q=update(w,a,y)
  self.assertTrue(any(x==0 for x in q)); self.assertTrue(q[0]>0)
 def test_no_leak(self):
  e=Env(0); self.assertFalse('hidden' in e.observation()); self.assertFalse('seed' in e.observation())
  self.assertTrue(set(BLIND).isdisjoint(a.force for a in ACTIONS))
 def test_budget(self):
  e=Env(1); e.step(1)
  while e.legal(): e.step(e.legal()[0])
  with self.assertRaises(ValueError): e.step(0)
 def test_blind_scoring(self):
  e=Env(7); exact=forecast(e.hidden)
  self.assertEqual(e.finish(e.hidden,exact),1.)
  e=Env(7); self.assertLess(e.finish((e.hidden+1)%len(HYPS),exact),1.)
 def test_verify(self):
  e=Env(99); run_episode(e,'info'); trace=e.trace()
  self.assertTrue(verify(trace,99))
  trace['records'][0]['y']+=1
  self.assertFalse(verify(trace,99))
 def test_exact_small(self):
  self.assertGreaterEqual(exact_ceiling(tuple(range(4)),2),exact_ceiling(tuple(range(4)),1))
  self.assertLessEqual(exact_ceiling(tuple(range(4)),2),1.)
if __name__=='__main__': unittest.main()
