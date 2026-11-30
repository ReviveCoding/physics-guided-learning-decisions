from wm_common import *
import joblib
from sklearn.ensemble import HistGradientBoostingRegressor
v=upstream('preplan'); dest=out('preplan')
v.P['namespace']='WM16-PREPLAN-20261129'
prog=v.a.PROGRESS
def historical():
 used=set()
 for version in ('14','15'):
  for file in (BASE/f'project_methods_v{version}/preplan').rglob('data_manifest.json'):
   for row in json.loads(file.read_text()).values():
    if isinstance(row,dict):used.update(row.get('root_source_seeds',[]))
 return used
upstream_block=v.a.blocked_seeds
def case(rep):
 used=historical()
 v.a.blocked_seeds=lambda:sorted(used|set(upstream_block()))
 source,draw=v.prepare_source(rep);frozen=joblib.load(v.a.V12/f'results/dev_{rep}/models.joblib')
 oldpath=BASE/f'project_methods_v15/preplan/results/replica_{rep}'
 weights=joblib.load(oldpath/'models.joblib');q=json.loads((oldpath/'results.json').read_text())['q']
 def features(role,n):
  data=draw(role,n);scale=data['scale'];truth=data['truth'];ens=v.a.ensemble_center(data,frozen)
  lo={}
  for k in ['ordinary','boundary']:
   s=weights[k];lo[k]=v.head_center(data,ens,s['theta'],s['scaler'])-q[k]*scale
  lo['full']=v.full_center(data,frozen)-q['full']*scale
  act={k:v.m.actions(x) for k,x in lo.items()};base=act['ordinary'];adj=np.maximum(0,base-1);idx=np.arange(n)
  x=np.column_stack([lo['ordinary'],lo['boundary'],lo['full'],scale,base,lo['ordinary'][idx,adj],lo['ordinary'][idx,base],data['full'].reshape(n,-1)])
  return x,truth,act,adj,lo['ordinary'][idx,adj]
 x,t,act,adj,score=features('fit',4096);i=np.arange(len(x));eligible=act['ordinary']>0
 target=t[i,adj]
 # Extra influence for unsafe upgrades that look close to admissible.
 near=score>=np.median(score[eligible])
 w=1+2*((target<0)&near)
 model=HistGradientBoostingRegressor(loss='quantile',quantile=.07,max_iter=100,max_leaf_nodes=9,min_samples_leaf=18,l2_regularization=2,random_state=291600+rep).fit(x[eligible],target[eligible],sample_weight=w[eligible])
 joblib.dump(model,dest/f'model{rep}.joblib',compress=3)
 def thresholds(s):return np.r_[np.unique(np.quantile(s,np.linspace(0,1,101))),np.inf]
 def select(scores,cuts,base,adj,t):
  idx=np.arange(len(base));eligible=base>0;oldbad=t[idx,base]<0
  for cut in cuts:
   take=eligible&(scores>=cut)
   if not np.any(take & ~oldbad & (t[idx,adj]<0)):return cut
  return np.inf
 def assess(choice,base,t):
  idx=np.arange(len(choice)); changed=choice!=base;ou=t[idx,base]<0;nu=t[idx,choice]<0
  best=np.where(t>=0,prog,0).max(1);op=(best>prog[base])&~ou;inc=prog[choice]-prog[base]
  return dict(roots=len(t),progress=prog[choice].mean(),gain=inc.mean(),interval=boot(inc),changes=sum(changed),opportunities=sum(op),captured=sum(op&(inc>0)&~nu),new_unsafe=sum(~ou&nu),avoided=sum(ou&~nu),unsafe=sum(nu),headroom=np.where(changed,np.maximum(0,best-prog[base]),0).mean())
 rows={};grids={};cuts={}
 for role,n in [('development',1024),('calibration',1024),('confirmation',1536)]:
  x,t,act,adj,score=features(role,n);base=act['ordinary'];row={};arrays=dict(truth=t,adjacent=adj,**act)
  for k,s in [('simple',score),('learned',model.predict(x))]:
   if role=='development':grids[k]=thresholds(s[base>0]);cuts[k]=select(s,grids[k],base,adj,t)
   if role=='calibration':cuts[k]=select(s,grids[k][grids[k]>=cuts[k]],base,adj,t)
   c=np.where((base>0)&(s>=cuts[k]),adj,base);arrays[k]=c;arrays[k+'_score']=s;row[k]=assess(c,base,t);row[k]['cut']=str(cuts[k]);row[k]['vs_full']=assess(c,act['full'],t)
  for k in act:row[k]=assess(act[k],base,t)
  np.savez_compressed(dest/f'{role}_{rep}.npz',**arrays)
  rows[role]=row
 save(dest/f'manifest{rep}.json',source.manifests);save(dest/f'rep{rep}.json',rows)
 print('PrePlan replica',rep,'complete',flush=True)
if __name__=='__main__':case(int(sys.argv[1]))
