from core import *
def solve(n,ctx,seed):
 rng=random.Random(seed);front=[]
 for i in range(40):
  route=nearest(n,ctx,rng,i/39);insert(front,evaluate(route,ctx),route)
 return front,True
