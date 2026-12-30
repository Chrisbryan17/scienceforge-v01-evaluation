"""Generate exact bounded certificates from replayed trace evidence."""
import json,pathlib
from independent import response
P=pathlib.Path(__file__).parent
rows=[]
for j in (1,2):
 for pol in ('info','gain','learned-71','learned-83'):
  f=P/'receipts'/f'rep{j}-{pol}.jsonl'
  rows.extend(json.loads(s) for s in f.read_text().splitlines()[:4])
lines=['import Proof','open ScienceForge']
for i,r in enumerate(rows):
 es=[]; w=[1]*24
 for rec in r['trace']['records']:
  a,y=rec['action'],rec['y']; f=(1,2,4,6)[a//2]; m=a%2
  es.append((f,m,y))
  for h in range(24):
   d=abs(response(h,f)-y)
   mul=(4,2,1)[d] if m==0 and d<=2 else (4,1)[d] if m==1 and d<=1 else 0
   w[h]*=mul
 evidence='['+', '.join(f'({f}, {m}, ({y} : Int))' for f,m,y in es)+']'
 lines.append(f'def e{i} : List (Nat × Nat × Int) := {evidence}')
 lines.append(f'theorem replay_{i} : (List.range 24).map (fun h => posterior h e{i}) = {w} := by decide')
lines+=['#print axioms ScienceForge.update_order_invariant','#print axioms replay_0']
(P/'TraceCertificates.lean').write_text('\n'.join(lines)+'\n')
print(f'{len(rows)} trace certificates generated; {len(rows)*24} exact unnormalized posterior masses')
