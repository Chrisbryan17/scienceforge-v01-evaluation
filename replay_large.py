"""Fresh banks; frozen Phase A policies; independent verified trace generation."""
import json, pathlib, hashlib
import numpy as np
from scienceforge import *
from campaign import MODELS
P=pathlib.Path(__file__).parent/'large';P.mkdir(exist_ok=True)
manifest=json.loads((MODELS/'freeze.json').read_text())
for n,h in manifest['models'].items():assert hashlib.sha256((MODELS/n).read_bytes()).hexdigest()==h
banks=(range(1000000,1016384),range(1100000,1116384))
r={}
for j,bank in enumerate(banks):
 rows={}
 for mode in ('info',71,83):
  w=np.array(json.loads((MODELS/f'policy-{mode}.json').read_text())['weights']) if isinstance(mode,int) else None
  rs=[]
  f=P/f'rep{j+1}-{mode}.jsonl'
  with f.open('w') as out:
   for s in bank:
    e=Env(s);v,_=run_episode(e,'learned' if w is not None else mode,w);t=e.trace();assert verify(t,s)
    rs.append(v);out.write(json.dumps({'seed':s,'trace':t},separators=(',',':'))+'\n')
  rows[str(mode)]=np.array(rs)
 x={}
 for s in (71,83):
  d=rows[str(s)]-rows['info'];m=d.mean();se=d.std(ddof=1)/np.sqrt(len(d))
  x[str(s)]={'delta':float(m),'approx95ci':[float(m-1.96*se),float(m+1.96*se)]}
 r[f'rep{j+1}']={'n':len(bank),'scores':{k:float(a.mean()) for k,a in rows.items()},'paired':x}
 print(r[f'rep{j+1}'],flush=True)
(P/'results.json').write_text(json.dumps(r,indent=2)+'\n')
