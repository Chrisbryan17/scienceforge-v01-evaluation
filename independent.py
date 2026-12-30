"""Independent pure-Python replay: does not import environment, likelihood, policy or score."""
import random
def response(h,x):
 family,rem=divmod(h,8); gain,offset=divmod(rem,2); gain+=2
 if family==0: y=gain*x
 elif family==1: y=(3*gain*x+x*x)//3
 else: y=(3*gain*x)//(x+2)
 return y+offset
def verify(trace,seed):
 try:
  rng=random.Random(seed); latent=rng.randrange(24); remaining=int(trace['budget'])
  if remaining<0 or remaining>4: return False
  for rec in trace['records']:
   i=rec['action']
   if not isinstance(i,int) or not 0<=i<8: return False
   f=(1,2,4,6)[i//2]; channel=i%2; remaining-=1+channel
   if remaining<0: return False
   noises=(-2,-1,-1,0,0,0,0,1,1,2) if channel==0 else (-1,0,0,0,0,1)
   y=response(latent,f)+noises[rng.randrange(len(noises))]
   if rec['y']!=y:return False
  r=trace['result']; h=r['h']; ps=r['forecast']
  if not isinstance(h,int) or not 0<=h<24 or len(ps)!=3 or any(type(x)!=int for x in ps): return False
  ident=int(h==latent); correct=sum(p==response(latent,x) for p,x in zip(ps,(3,5,7)))
  return r['identity']==ident and r['blind_correct']==correct and r['reward']==(3*ident+correct)/6
 except (IndexError,KeyError,ValueError,TypeError): return False
