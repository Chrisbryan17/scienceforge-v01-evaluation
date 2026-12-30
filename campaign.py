import argparse, hashlib, json, pathlib
import numpy as np
from scienceforge import *
P=pathlib.Path(__file__).parent
MODELS=P/'models'; RECEIPTS=P/'receipts'
for p in (MODELS,RECEIPTS): p.mkdir(exist_ok=True)
TRAIN=range(100000,103000)
DEV=range(200000,200256)
HELD=(range(300000,300512),range(400000,400512))
SEEDS=(71,83)
POLICIES=('random','fixed','info','gain')
def metrics(policy,seeds,weights=None,tracefile=None):
 rng=np.random.default_rng(2234); all_rows=[]; out=[]
 for s in seeds:
  e=Env(s); r,_=run_episode(e,policy,weights,rng)
  t=e.trace()
  assert verify(t,s)
  out.append([r,t['result']['identity'],t['result']['blind_correct']/3, e.initial-e.budget])
  if tracefile: all_rows.append({'seed':s,'trace':t})
 a=np.array(out)
 if tracefile:
  tracefile.write_text(''.join(json.dumps(t,separators=(',',':'))+'\n' for t in all_rows))
 return {'n':len(a),'reward':a[:,0].mean(),'identity':a[:,1].mean(),'forecast':a[:,2].mean(),'mean_cost':a[:,3].mean(),'se_reward':a[:,0].std(ddof=1)/np.sqrt(len(a))}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def train():
 if (MODELS/'freeze.json').exists(): raise RuntimeError('already frozen')
 frozen={}
 for seed in SEEDS:
  rng=np.random.default_rng(seed); weights=np.zeros(17); base=.45; hist=[]; best=(-1,None)
  # Prespecified checkpoint-only model selection on fixed development partition.
  for i in TRAIN:
   e=Env(i); r,logs=run_episode(e,'learned',weights,rng,True)
   grad=np.sum(logs,axis=0)
   weights += .018*(r-base)*grad
   weights=np.clip(weights,-15,15); base=.985*base+.015*r
   if (i-TRAIN.start+1)%750==0:
    dev=metrics('learned',DEV,weights); hist.append({'steps':i-TRAIN.start+1,**dev})
    if dev['reward']>best[0]: best=(dev['reward'],weights.copy())
  p=MODELS/f'policy-{seed}.json'
  p.write_text(json.dumps({'seed':seed,'weights':best[1].tolist(),'dev_history':hist,'train_seeds':[TRAIN.start,TRAIN.stop],'dev_seeds':[DEV.start,DEV.stop]},indent=2)+'\n')
  frozen[p.name]=sha(p)
  print(seed,hist,flush=True)
 manifest={'models':frozen,'code':{n:sha(P/n) for n in ('scienceforge.py','independent.py','campaign.py','Proof.lean')},'heldout':[[r.start,r.stop] for r in HELD]}
 (MODELS/'freeze.json').write_text(json.dumps(manifest,indent=2)+'\n')
 print('FROZEN',manifest,flush=True)
def evaluate():
 freeze=json.loads((MODELS/'freeze.json').read_text())
 for n,h in freeze['models'].items():assert sha(MODELS/n)==h
 for n,h in freeze['code'].items():assert sha(P/n)==h
 results={}
 for j,seeds in enumerate(HELD):
  modes={}
  for pol in POLICIES:
   modes[pol]=metrics(pol,seeds,tracefile=RECEIPTS/f'rep{j+1}-{pol}.jsonl')
  for seed in SEEDS:
   weights=np.array(json.loads((MODELS/f'policy-{seed}.json').read_text())['weights'])
   modes[f'learned-{seed}']=metrics('learned',seeds,weights,RECEIPTS/f'rep{j+1}-learned-{seed}.jsonl')
  results[f'replication-{j+1}']=modes
  print(j,modes,flush=True)
 (RECEIPTS/'results.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':
 ap=argparse.ArgumentParser(); ap.add_argument('mode',choices=['train','evaluate']); a=ap.parse_args()
 if a.mode=='train': train()
 else: evaluate()
