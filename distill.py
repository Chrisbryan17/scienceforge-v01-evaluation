"""Amortized exact Bellman teacher; no planning at learned inference time."""
from scienceforge import *
import hashlib,json,pathlib, argparse
from functools import lru_cache
P=pathlib.Path(__file__).parent
D=P/'distilled'; D.mkdir(exist_ok=True)
TRAIN=range(500000,503000)
DEV=range(600000,600512)
TEST=(range(700000,704096),range(800000,804096))
SEEDS=(121,151)
@lru_cache(None)
def exact_terminal(w):
 den=sum(w)
 groups=[]
 for f in BLIND:
  bins={}
  for h,x in enumerate(w):
   y=law(h,f);bins[y]=bins.get(y,0)+x
  groups.append(max(bins.values()))
 return Fraction(3*max(w)+sum(groups),6*den)
@lru_cache(None)
def teacher_q(w,b):
 out=[]; den=sum(w)
 for a in ACTIONS:
  if a.cost>b:continue
  ys,L=likelihood(a); v=Fraction(0)
  for k,y in enumerate(ys):
   mass=sum(x*int(l) for x,l in zip(w,L[:,k]))
   if mass: v+=Fraction(mass,den*sum(NOISE[a.mode]))*teacher_v(update(w,a,int(y)),b-a.cost)
  out.append(v)
 return tuple(out)
@lru_cache(None)
def teacher_v(w,b): return max((exact_terminal(w),)+teacher_q(w,b))
@lru_cache(maxsize=12000)
def row_features(w,b):
 legal,X=feature_matrix(w,b); p=normalize(w)
 # Shared nonlinear basis + law posterior/action interactions; no teacher lookup.
 out=[]
 for i,x in zip(legal,X):
  a=ACTIONS[i]; interaction=np.outer(x[1:],p).ravel()
  pair=np.outer(x[1:],x[1:])[np.triu_indices(len(x)-1)]
  out.append(np.concatenate([x,p,interaction,pair,np.eye(8)[i],np.eye(5)[b]]))
 return legal,np.array(out)
def rollout(seed,policy,w=None,record=False,rng=None):
 e=Env(seed); states=[]
 while e.legal():
  if record:states.append((e.w,e.budget))
  if policy=='teacher':
   q=teacher_q(e.w,e.budget); i=e.legal()[q.index(max(q))]
  elif policy=='distilled':
   legal,X=row_features(e.w,e.budget); i=legal[int(np.argmax(X@w))]
  elif policy=='random':i=rng.choice(e.legal())
  else:
   legal,X=feature_matrix(e.w,e.budget);i=legal[int(np.argmax(X[:,1]))]
  e.step(int(i))
 h,p=decision(e.w);r=e.finish(h,p);t=e.trace();assert verify(t,seed)
 return r,t,states
def fit(states,rng,reg):
 # Sample unique development-independent states, learn centered teacher Q-action
 # advantages by ridge regression; deployment scores a matrix-vector product.
 X=[]; Y=[]
 sampled=rng.choice(len(states),size=len(states),replace=True)
 for j in sampled:
  w,b=states[j];_,F=row_features(w,b)
  v=np.array([float(x) for x in teacher_q(w,b)])
  F=F-F.mean(axis=0);v=v-v.mean()
  X.extend(F);Y.extend(v)
 X=np.array(X); Y=np.array(Y)
 return np.linalg.solve(X.T@X+reg*np.eye(X.shape[1]),X.T@Y)
def hashf(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def train():
 assert not (D/'freeze.json').exists()
 rng=np.random.default_rng(44);states=set()
 for s in TRAIN:
  _,_,ss=rollout(s,('teacher','info','random')[s%3],record=True,rng=rng);states.update(ss)
 states=sorted(states)
 assert teacher_v(prior(),4)==Fraction(900857,1080000)
 print('train unique states',len(states),'exact value',teacher_v(prior(),4),flush=True)
 frozen={}
 for seed in SEEDS:
  choices=[]
  for reg in (.001,.03,.3,3.):
   w=fit(states,np.random.default_rng(seed),reg)
   score=np.mean([rollout(s,'distilled',w)[0] for s in DEV])
   choices.append((score,reg,w))
  best=max(choices,key=lambda x:x[0])
  f=D/f'{seed}.json'
  f.write_text(json.dumps({'seed':seed,'reg':best[1],'dev_choices':[[float(x),r] for x,r,_ in choices],'weights':best[2].tolist(),'train_unique_states':len(states)},indent=2)+'\n')
  frozen[f.name]=hashf(f)
  print(seed,[(float(x),r) for x,r,_ in choices],flush=True)
 (D/'freeze.json').write_text(json.dumps({'models':frozen,'code':{n:hashf(P/n) for n in ['distill.py','scienceforge.py','independent.py']},'heldout':[[r.start,r.stop] for r in TEST]},indent=2)+'\n')
def test():
 manifest=json.loads((D/'freeze.json').read_text())
 for p,h in manifest['models'].items():assert hashf(D/p)==h
 for p,h in manifest['code'].items():assert hashf(P/p)==h
 report={}
 for j,bank in enumerate(TEST):
  rows={}
  for policy in ('teacher','info',*SEEDS):
   w=np.array(json.loads((D/f'{policy}.json').read_text())['weights']) if isinstance(policy,int) else None
   rs=[];lines=[]
   for s in bank:
    r,t,_=rollout(s,'distilled' if w is not None else policy,w)
    rs.append(r);lines.append(json.dumps({'seed':s,'trace':t},separators=(',',':')))
   (D/f'rep{j+1}-{policy}.jsonl').write_text('\n'.join(lines)+'\n')
   rows[str(policy)]=np.array(rs)
  res={p:float(x.mean()) for p,x in rows.items()}
  stats={}
  for seed in SEEDS:
   x=rows[str(seed)]-rows['info'];m=x.mean();se=x.std(ddof=1)/np.sqrt(len(x))
   stats[str(seed)]={'delta':float(m),'95_ci':[float(m-1.96*se),float(m+1.96*se)]}
  report[f'rep{j+1}']={'n':len(bank),'scores':res,'vs_info':stats}
  print(report[f'rep{j+1}'],flush=True)
 (D/'results.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('mode',choices=('train','test'));a=p.parse_args()
 (train if a.mode=='train' else test)()
