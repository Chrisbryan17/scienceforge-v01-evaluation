"""Independent exact expectation enumerates latent-weighted evidence branches.
Policy computation intentionally shared, transition, likelihood and reward not shared."""
from independent import response
from fractions import Fraction
from functools import cache
from math import gcd
from collections import Counter
from scienceforge import feature_matrix
import numpy as np,json,pathlib
P=pathlib.Path(__file__).parent
@cache
def table(i):
 f=(1,2,4,6)[i//2]
 noise=Counter((-2,-1,-1,0,0,0,0,1,1,2) if i%2==0 else (-1,0,0,0,0,1))
 by={}
 for h in range(24):
  for z,m in noise.items():
   y=response(h,f)+z
   by.setdefault(y,[0]*24)[h]=m
 return tuple(tuple(v) for v in by.values()),sum(noise.values())
def normalize(w):
 q=gcd(*w);return tuple(x//q for x in w)
def stop(w):
 best=[]
 for f in (3,5,7):
  d={}
  for h,x in enumerate(w):d[response(h,f)]=d.get(response(h,f),0)+x
  best.append(max(d.values()))
 return Fraction(3*max(w)+sum(best),6*sum(w))
def run(weights=None,kind='info'):
 @cache
 def v(w,b):
  if not b:return stop(w)
  legal,X=feature_matrix(w,b)
  i=legal[int(np.argmax(X@weights if weights is not None else X[:,1 if kind=='info' else 2]))]
  branches,base=table(i);total=Fraction()
  for l in branches:
   s=tuple(x*z for x,z in zip(w,l));m=sum(s)
   if m:total+=Fraction(m,base*sum(w))*v(normalize(s),b-1-i%2)
  return total
 return v((1,)*24,4)
expected=json.loads((P/'receipts/exact-policy.json').read_text())
actual={}
for kind in ('info','gain','RL-71','RL-83'):
 weights=None if kind in ('info','gain') else np.array(json.loads((P/'models'/f'policy-{kind[3:]}.json').read_text())['weights'])
 x=run(weights,kind)
 assert str(x)==expected[kind]['fraction']
 actual[kind]={'fraction':str(x),'value':float(x)}
(P/'receipts/independent-exact-policy.json').write_text(json.dumps(actual,indent=2)+'\n')
print(actual)
