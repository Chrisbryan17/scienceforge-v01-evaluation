import json, pathlib, copy, hashlib
from independent import verify
import numpy as np
P=pathlib.Path(__file__).parent/'receipts'
total=mutations=0
for f in sorted(P.glob('rep*-*.jsonl')):
 for s in f.read_text().splitlines():
  row=json.loads(s); seed=row['seed']; t=row['trace']; assert verify(t,seed); total+=1
  for k in ('observation','illegal_action','reward','forecast','identity'):
   m=copy.deepcopy(t)
   if k=='observation': m['records'][0]['y']+=1000
   elif k=='illegal_action':m['records'][0]['action']=99
   elif k=='reward':m['result']['reward']+=.01
   elif k=='forecast':m['result']['forecast'][0]='bad'
   elif k=='identity':m['result']['identity']^=1
   assert not verify(m,seed),(f,seed,k); mutations+=1
paired={}
for j in (1,2):
 def read(pol):
  return np.array([json.loads(r)['trace']['result']['reward'] for r in (P/f'rep{j}-{pol}.jsonl').read_text().splitlines()])
 for seed in (71,83):
  x=read(f'learned-{seed}')-read('info')
  se=x.std(ddof=1)/np.sqrt(len(x)); mean=x.mean()
  paired[f'rep{j}-learned-{seed}']={'difference':mean,'approx_95_ci':[mean-1.96*se,mean+1.96*se]}
receipt={'replays':total,'mutations_rejected':mutations,'paired_vs_info':paired}
(P/'audit.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(receipt)
