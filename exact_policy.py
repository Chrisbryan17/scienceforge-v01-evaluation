"""Exact expected score of each deterministic policy, enumerating all outcomes."""
from distill import *
from finetune import F
from campaign import MODELS
def value(selector):
 @lru_cache(None)
 def V(w,b):
  if not b:return exact_terminal(w)
  i=selector(w,b);a=ACTIONS[i]; ys,L=likelihood(a);den=sum(w);res=Fraction()
  for j,y in enumerate(ys):
   q=sum(x*int(l) for x,l in zip(w,L[:,j]))
   if q:res+=Fraction(q,den*sum(NOISE[a.mode]))*V(update(w,a,int(y)),b-a.cost)
  return res
 return V(prior(),4)
def evaluate():
 report={}
 def record(name,sel):
  x=value(sel);report[name]={'fraction':str(x),'value':float(x)}
  print(name,report[name],flush=True)
 def heuristic(w,b,k):
  legal,X=feature_matrix(w,b);return legal[int(np.argmax(X[:,k]))]
 record('info',lambda w,b:heuristic(w,b,1))
 record('gain',lambda w,b:heuristic(w,b,2))
 for seed in (71,83):
  p=np.array(json.loads((MODELS/f'policy-{seed}.json').read_text())['weights'])
  record(f'RL-{seed}',lambda w,b:feature_matrix(w,b)[0][int(np.argmax(feature_matrix(w,b)[1]@p))])
 for seed in SEEDS:
  p=np.array(json.loads((D/f'{seed}.json').read_text())['weights'])
  record(f'distill-{seed}',lambda w,b:row_features(w,b)[0][int(np.argmax(row_features(w,b)[1]@p))])
  if (F/f'{seed}.json').exists():
   m=json.loads((F/f'{seed}.json').read_text());p=np.array(m['distilled_weights']);r=np.array(m['residual'])
   record(f'finetune-{seed}',lambda w,b:row_features(w,b)[0][int(np.argmax(40*row_features(w,b)[1]@p+feature_matrix(w,b)[1]@r))])
 report['oracle']={'fraction':'900857/1080000','value':900857/1080000}
 (P/'receipts'/'exact-policy.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__': evaluate()
