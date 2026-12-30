"""RL fine-tune a distilled policy with reward-only REINFORCE residuals."""
from distill import *
from scienceforge import *
F=P/'finetuned'; F.mkdir(exist_ok=True)
TRAIN2=range(900000,904000); DEV2=range(910000,911024)
TEST2=(range(920000,924096),range(930000,934096))
def policy(seed,w,resid,rng=None,learn=False):
 e=Env(seed); logs=[]
 while e.legal():
  legal,X=feature_matrix(e.w,e.budget); _,Z=row_features(e.w,e.budget)
  z=40*(Z@w)+X@resid; z-=z.max(); p=np.exp(z);p/=p.sum()
  j=int(rng.choice(len(p),p=p)) if learn else int(z.argmax())
  logs.append(X[j]-p@X);e.step(legal[j])
 h,pred=decision(e.w);r=e.finish(h,pred);t=e.trace();assert verify(t,seed)
 return r,t,logs
def train2():
 assert not (F/'freeze.json').exists()
 hashes={}
 for s in SEEDS:
  w=np.array(json.loads((D/f'{s}.json').read_text())['weights'])
  rng=np.random.default_rng(s+100);resid=np.zeros(17);base=.82;hist=[];best=(-1,None)
  for n,i in enumerate(TRAIN2,1):
   r,_,logs=policy(i,w,resid,rng,True);grad=np.sum(logs,axis=0)
   resid+=.008*((r-base)*grad-.004*resid)
   base=.99*base+.01*r
   if n%1000==0:
    sc=float(np.mean([policy(seed,w,resid)[0] for seed in DEV2]));hist.append([n,sc])
    if sc>best[0]:best=(sc,resid.copy())
  f=F/f'{s}.json';f.write_text(json.dumps({'teacher_seed':s,'distilled_weights':w.tolist(),'residual':best[1].tolist(),'dev':hist},indent=2)+'\n')
  hashes[f.name]=hashf(f);print(s,hist,flush=True)
 (F/'freeze.json').write_text(json.dumps({'models':hashes,'code':{n:hashf(P/n) for n in ['finetune.py','distill.py','scienceforge.py','independent.py']},'heldout':[[r.start,r.stop] for r in TEST2]},indent=2)+'\n')
def test2():
 manifest=json.loads((F/'freeze.json').read_text())
 for p,h in manifest['models'].items():assert hashf(F/p)==h
 for p,h in manifest['code'].items():assert hashf(P/p)==h
 report={}
 for j,bank in enumerate(TEST2):
  rows={}
  for mode in ('info','teacher',*SEEDS):
   if isinstance(mode,int):
    model=json.loads((F/f'{mode}.json').read_text());w=np.array(model['distilled_weights']);res=np.array(model['residual'])
   rs=[];lines=[]
   for s in bank:
    if isinstance(mode,int):r,t,_=policy(s,w,res)
    else:r,t,_=rollout(s,mode)
    rs.append(r);lines.append(json.dumps({'seed':s,'trace':t},separators=(',',':')))
   (F/f'rep{j+1}-{mode}.jsonl').write_text('\n'.join(lines)+'\n');rows[str(mode)]=np.array(rs)
  scores={k:float(v.mean()) for k,v in rows.items()}
  stats={}
  for s in SEEDS:
   x=rows[str(s)]-rows['info'];m=x.mean();se=x.std(ddof=1)/np.sqrt(len(x))
   stats[str(s)]={'delta':float(m),'95_ci':[float(m-1.96*se),float(m+1.96*se)]}
  report[f'rep{j+1}']={'n':len(bank),'scores':scores,'vs_info':stats}
  print(report[f'rep{j+1}'],flush=True)
 (F/'results.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('mode',choices=('train','test'));args=a.parse_args()
 (train2 if args.mode=='train' else test2)()
