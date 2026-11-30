from core import *
from geo_heuristic import solve as geo
def solve(n,ctx,seed):
 rng=random.Random(seed);front,_=geo(n,ctx,seed)
 for restart in range(4):
  route=nearest(n,ctx,rng,rng.random());v=evaluate(route,ctx);weights=[rng.random()+.1 for _ in range(3)]
  def score(v):return math.inf if v is None else sum(w*x/s for w,x,s in zip(weights,v,(100,5,1)))
  for step in range(150):
   i,j=sorted(rng.sample(range(n),2));trial=route[:i]+route[i:j+1][::-1]+route[j+1:];u=evaluate(trial,ctx);insert(front,u,trial)
   delta=score(u)-score(v);T=2*(.01**(step/149))
   if u is not None and (delta<=0 or rng.random()<math.exp(-delta/T)):route,v=trial,u
 return front,True
