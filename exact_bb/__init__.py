from core import *
from geo_heuristic import solve as geo
def solve(n,ctx,seed,budget=1500):
 front,_=geo(n,ctx,seed);D,R,_,C,L=ctx;count=0;complete=True
 mins=[min(D[i][j] for j in range(n+1) if j!=i) for i in range(n+1)]
 rmins=[min(L[i][j] for j in range(n+1) if j!=i) for i in range(n+1)]
 def dfs(route,rem,a,d,r):
  nonlocal count,complete
  if count>=budget:complete=False;return
  count+=1
  lb=d+mins[a]+sum(mins[i] for i in rem)
  bound=(lb,r+rmins[a]+sum(rmins[i] for i in rem),max(0,math.ceil(lb/C-1e-10)-1))
  if any(dominates(v,bound) for v,_ in front):return
  if not rem:insert(front,evaluate(route,ctx),route);return
  for b in sorted(rem,key=lambda b:D[a][b]):
   if count>=budget:complete=False;break
   dfs(route+[b],rem-{b},b,d+D[a][b],r+L[a][b])
 dfs([],set(range(1,n+1)),0,0.,0.)
 return front,complete
