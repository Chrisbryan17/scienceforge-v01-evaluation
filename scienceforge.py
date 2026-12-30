"""Finite active system identification, dimensionless toy response laws."""
import math, random
from dataclasses import dataclass
from functools import lru_cache
from fractions import Fraction
from math import gcd
import numpy as np
HYPS=tuple((family,k,b) for family in range(3) for k in range(2,6) for b in range(2))
BLIND=(3,5,7)
NOISE=((1,2,4,2,1),(1,4,1))
BUDGET=4
@dataclass(frozen=True)
class Action:
 force:int
 mode:int
 @property
 def cost(self): return 1+self.mode
ACTIONS=tuple(Action(f,m) for f in (1,2,4,6) for m in range(2))
def law(h,f):
 family,k,b=HYPS[h]
 return b+(k*f if family==0 else k*f+f*f//3 if family==1 else k*3*f//(f+2))
def forecast(h): return tuple(law(h,f) for f in BLIND)
PRED=np.array([forecast(h) for h in range(len(HYPS))])
@lru_cache(None)
def likelihood(a):
 means=np.array([law(h,a.force) for h in range(len(HYPS))])
 kernel=NOISE[a.mode]; r=len(kernel)//2
 ys=np.arange(min(means)-r,max(means)+r+1)
 offsets=ys[None,:]-means[:,None]+r
 L=np.where((offsets>=0)&(offsets<len(kernel)),np.array(kernel)[np.clip(offsets,0,len(kernel)-1)],0)
 return ys,L
def prior(): return tuple(1 for _ in HYPS)
def update(w,a,y):
 ys,L=likelihood(a)
 if y<ys[0] or y>ys[-1]: raise ValueError('impossible observation')
 p=tuple(int(x)*int(z) for x,z in zip(w,L[:,int(y-ys[0])]))
 g=math.gcd(*p)
 if not g: raise ValueError('impossible observation')
 return tuple(x//g for x in p)
def normalize(w):
 z=np.asarray(w,dtype=float); return z/z.sum()
def decision(w):
 p=normalize(w)
 return int(np.argmax(p)),tuple(int(np.bincount(PRED[:,j],weights=p).argmax()) for j in range(len(BLIND)))
def proxy_score(p):
 return .5*p.max()+.5*sum(np.bincount(PRED[:,j],weights=p).max() for j in range(len(BLIND)))/len(BLIND)
def entropy(p):
 p=p[p>0]
 return -float(np.dot(p,np.log(p)))
class Env:
 def __init__(self,seed,budget=BUDGET):
  self.rng=random.Random(seed); self.hidden=self.rng.randrange(len(HYPS)); self.w=prior(); self.budget=budget; self.initial=budget
  self.records=[]; self.done=False; self.result=None
 def legal(self): return [i for i,a in enumerate(ACTIONS) if a.cost<=self.budget] if not self.done else []
 def observation(self): return {'posterior':self.w,'budget':self.budget,'records':tuple((x['action'],x['y']) for x in self.records),'legal':tuple(self.legal())}
 def step(self,i):
  if i not in self.legal(): raise ValueError('illegal action')
  a=ACTIONS[i]; kernel=NOISE[a.mode]; u=self.rng.randrange(sum(kernel))
  j=0
  while u>=kernel[j]: u-=kernel[j]; j+=1
  y=law(self.hidden,a.force)+j-len(kernel)//2
  self.w=update(self.w,a,y); self.budget-=a.cost
  self.records.append({'action':i,'y':y})
  return self.observation()
 def finish(self,h,pred):
  if self.done: raise ValueError('done')
  if not 0<=h<len(HYPS) or len(pred)!=len(BLIND): raise ValueError('invalid decision')
  self.done=True
  ident=int(h==self.hidden); blind=sum(int(a==b) for a,b in zip(pred,forecast(self.hidden)))
  self.result={'h':int(h),'forecast':list(map(int,pred)),'identity':ident,'blind_correct':blind,'reward':(len(BLIND)*ident+blind)/(2*len(BLIND))}
  return self.result['reward']
 def trace(self):
  if not self.done: raise ValueError('unfinished')
  return {'budget':self.initial,'records':list(self.records),'result':dict(self.result)}
def features(w,budget,i):
 a=ACTIONS[i]; p=normalize(w); _,L=likelihood(a)
 J=p[:,None]*L/float(sum(NOISE[a.mode])); q=J.sum(axis=0)
 expected_entropy=0.; expected_score=0.
 for n in np.flatnonzero(q):
  pn=J[:,n]/q[n]
  expected_entropy+=q[n]*entropy(pn); expected_score+=q[n]*proxy_score(pn)
 ig=entropy(p)-expected_entropy; gain=expected_score-proxy_score(p)
 return np.array([1.,ig/a.cost,gain/a.cost,ig,gain,a.cost/2,a.force/6,budget/4,
                  (budget/4)*a.cost/2,p.max()*a.cost/2, p.max()*a.force/6, p.max()*ig,
                  int(a.force==1),int(a.force==2),int(a.force==4),int(a.force==6),a.mode])
@lru_cache(maxsize=8192)
def feature_matrix(w,budget):
 legal=tuple(i for i,a in enumerate(ACTIONS) if a.cost<=budget)
 return legal,np.array([features(w,budget,i) for i in legal])
def run_episode(e,policy,weights=None,rng=None,learn=False):
 logs=[]
 while e.legal():
  if policy=='random': i=rng.choice(e.legal())
  elif policy=='fixed': i=6  # largest cheap intervention, repeatedly
  else:
   legal,X=feature_matrix(e.w,e.budget)
   if policy=='info': i=legal[int(np.argmax(X[:,1]))]
   elif policy=='gain': i=legal[int(np.argmax(X[:,2]))]
   elif policy=='learned':
    z=X@weights; z-=z.max(); p=np.exp(z); p/=p.sum()
    j=int(rng.choice(len(p),p=p)) if learn else int(z.argmax())
    logs.append(X[j]-p@X); i=legal[j]
   else: raise ValueError(policy)
  e.step(int(i))
 h,pred=decision(e.w); r=e.finish(h,pred)
 return r,logs
def exact_ceiling(subset,budget):
 """Exact rational Bellman recursion, all allowed experiments on subset."""
 w=tuple(int(i in subset) for i in range(len(HYPS)))
 @lru_cache(None)
 def V(w,b):
  den=sum(w); groups=[]
  for j in range(len(BLIND)):
   d={}
   for h,x in enumerate(w): d[forecast(h)[j]]=d.get(forecast(h)[j],0)+x
   groups.append(max(d.values()))
  best=Fraction(len(BLIND)*max(w)+sum(groups),2*len(BLIND)*den)
  for a in ACTIONS:
   if a.cost>b: continue
   ys,L=likelihood(a); exp=Fraction(0)
   for col,y in enumerate(ys):
    mass=sum(int(l)*x for l,x in zip(L[:,col],w))
    if mass: exp+=Fraction(mass,den*sum(NOISE[a.mode]))*V(update(w,a,int(y)),b-a.cost)
   best=max(best,exp)
  return best
 return V(w,budget)
from independent import verify
