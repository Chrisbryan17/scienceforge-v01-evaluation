import json,pathlib,unittest
from unittest.mock import patch
import numpy as np
import scienceforge as s
class NoOracle(unittest.TestCase):
 def test_frozen_path_requires_no_exact_planning(self):
  for seed in (71,83):
   model=json.loads((pathlib.Path(__file__).parent/'models'/f'policy-{seed}.json').read_text())
   weights=np.array(model['weights'])
   with patch.object(s,'exact_ceiling',side_effect=AssertionError('oracle accessed')):
    for episode in range(15):
     e=s.Env(1200000+episode);s.run_episode(e,'learned',weights);self.assertTrue(s.verify(e.trace(),1200000+episode))
if __name__=='__main__': unittest.main()
