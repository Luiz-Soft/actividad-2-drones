import math,random,json

def generate(n):
 r=random.Random(n); boxes=[[35,35,45,45],[65,20,75,30],[20,65,30,75]]; p=[[0,0]]
 while len(p)<=n:
  x,y=r.uniform(0,100),r.uniform(0,100)
  if not any(a<=x<=c and b<=y<=d for a,b,c,d in boxes): p.append([x,y])
 return dict(points=p,polygons=[[[a,b],[c,b],[c,d],[a,d]] for a,b,c,d in boxes],stations=[[0,0],[100,0],[0,100],[100,100],[50,50]],capacity=200)

def visible(a,b,polys):
 # Segment clipping against closed rectangular polygons.
 for poly in polys:
  lo,hi=0.,1.
  for k in range(2):
   x,y=min(p[k] for p in poly),max(p[k] for p in poly); d=b[k]-a[k]
   if abs(d)<1e-12:
    if not x<=a[k]<=y: lo,hi=1,0;break
   else:
    u,v=sorted(((x-a[k])/d,(y-a[k])/d));lo=max(lo,u);hi=min(hi,v)
  if lo<=hi:return False
 return True

def prepare(data):
 p=data['points']; s=data['stations']; polys=data['polygons']; nodes=p+s
 for poly in polys:
  cx=sum(x[0] for x in poly)/len(poly);cy=sum(x[1] for x in poly)/len(poly)
  nodes += [[x+(.1 if x>cx else -.1),y+(.1 if y>cy else -.1)] for x,y in poly]
 m=len(nodes);D=[[math.inf]*m for _ in nodes];R=[[math.inf]*m for _ in nodes]
 for i,a in enumerate(nodes):
  D[i][i]=R[i][i]=0
  for j,b in enumerate(nodes):
   if i!=j and visible(a,b,polys):
    d=math.dist(a,b);D[i][j]=d;R[i][j]=d*sum(1/(1+math.dist([(a[0]+b[0])/2,(a[1]+b[1])/2],c)) for c in [(40,40),(70,25),(25,70)])
 L=[row[:] for row in R]
 # Floyd-Warshall: minimum risk relaxation and shortest distance with associated risk.
 for k in range(m):
  for i in range(m):
   for j in range(m):
    L[i][j]=min(L[i][j],L[i][k]+L[k][j])
    if D[i][k]+D[k][j]<D[i][j]:D[i][j]=D[i][k]+D[k][j];R[i][j]=R[i][k]+R[k][j]
 return D,R,list(range(len(p),len(p)+len(s))),data['capacity'],L

def evaluate(route,ctx):
 D,R,S,C,L=ctx; d=r=0.; stops=0; battery=C;a=0
 for b in (*route,0):
  reserve=min(D[b][s] for s in S) if b else 0
  if D[a][b]+reserve>battery+1e-9:
   choices=[s for s in S if D[a][s]<=battery+1e-9 and D[s][b]+reserve<=C+1e-9]
   if not choices:return None
   s=min(choices,key=lambda s:D[a][s]+D[s][b]);d+=D[a][s];r+=R[a][s];battery=C;stops+=1;a=s
  d+=D[a][b];r+=R[a][b];battery-=D[a][b];a=b
 return d,r,stops

def dominates(a,b):return all(x<=y for x,y in zip(a,b)) and any(x<y for x,y in zip(a,b))
def insert(front,v,route):
 if v is None or any(w==v or dominates(w,v) for w,_ in front):return
 front[:]=[(w,p) for w,p in front if not dominates(v,w)];front.append((v,tuple(route)))
def nearest(n,ctx,rng,alpha):
 D,R,_,_,_=ctx;rem=set(range(1,n+1));route=[];a=0
 while rem:
  b=min(rem,key=lambda b:(alpha*D[a][b]/100+(1-alpha)*R[a][b]/5)*rng.uniform(.8,1.2));route.append(b);rem.remove(b);a=b
 return route
