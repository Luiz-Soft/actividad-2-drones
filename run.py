import argparse,csv,time,tracemalloc,statistics,itertools,json,math
from pathlib import Path
from core import generate,prepare
import exact_bb,geo_heuristic,metaheuristic

def hv(front,ref):
 pts=[v for v,_ in front];total=0;xs=sorted(set([v[0] for v in pts]+[ref[0]]))
 for a,b in zip(xs,xs[1:]):
  active=[v for v in pts if v[0]<=a];ys=sorted(set([v[1] for v in active]+[ref[1]]))
  for c,d in zip(ys,ys[1:]):
   z=min((v[2] for v in active if v[1]<=c),default=ref[2]);total+=(b-a)*(d-c)*(ref[2]-z)
 return total/math.prod(ref)
def diversity(front,ref):
 return statistics.mean(math.dist([x/y for x,y in zip(a,ref)],[x/y for x,y in zip(b,ref)]) for (a,_),(b,_) in itertools.combinations(front,2)) if len(front)>1 else 0

def main():
 parser=argparse.ArgumentParser();parser.add_argument('instances',nargs='*');args=parser.parse_args();paths=args.instances
 if not paths:
  paths=[]
  for n in (10,15,20,25):
   p=Path(f'dataset/n{n}.json');p.write_text(json.dumps(generate(n),indent=2));paths.append(p)
 rows=[];archives={}
 for path in paths:
  data=json.loads(Path(path).read_text());n=len(data['points'])-1;ctx=prepare(data);runs=[]
  for name,mod in [('BB',exact_bb),('Geo',geo_heuristic),('SA',metaheuristic)]:
   for seed in range(5):
    tracemalloc.start();t=time.perf_counter();front,complete=mod.solve(n,ctx,seed);elapsed=time.perf_counter()-t;_,peak=tracemalloc.get_traced_memory();tracemalloc.stop();runs.append((name,seed,front,complete,elapsed,peak))
  ref=[max(v[i] for _,_,f,_,_,_ in runs for v,_ in f)*1.1+1e-6 for i in range(3)]
  for name,seed,f,complete,t,peak in runs:
   rows.append(dict(n=n,algorithm=name,seed=seed,seconds=t,peak_kib=peak/1024,hypervolume=hv(f,ref),diversity=diversity(f,ref),size=len(f),complete=complete));archives[f'{n}-{name}-{seed}']={'reference':ref,'front':f}
  print(n,flush=True)
 with open('results/metrics.csv','w') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 Path('results/fronts.json').write_text(json.dumps(archives,indent=2))
if __name__=='__main__':main()
