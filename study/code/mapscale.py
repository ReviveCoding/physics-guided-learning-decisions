from wm_common import *
import pickle,joblib,multiprocessing as mp
from sklearn.ensemble import HistGradientBoostingRegressor as HGB
v=upstream('mapscale');r=v.r;dst=out('mapscale')
experts,base,_,_,old12,union,uth,mu=v.controls()
with (BASE/'project_methods_v15/mapscale/models.pkl').open('rb') as stream:old15=pickle.load(stream)['mean']
r.m.s.CFG.update(namespace='WM16_MAP_20261129',experiment_id='WM16_MAPSCALE')
def observation(oc,cc,old,can,raw,cf):
 model,idx,threshold=old12['v12_full19'];g=model.predict(oc[:,idx])/1000>threshold;fi=int(g@(2**np.arange(5)))
 fx=v.u.features(oc,cc,old,can,raw);score=union.predict(fx)/1000
 ui=int(score.argmax()) if score.max()-score[0]>uth else 0
 pred=old15.predict(fx[:63])/1000;oi=int(pred.argmax()) if pred.max()>.02 else 31
 fm=r.apply_choice(old,raw,g);dis=np.mean(fm!=raw,axis=(1,2));x=np.r_[dis.mean(),dis,oc.mean(0),oc.std(0),cc.mean(0),g,fm.mean((1,2)),(old!=can).mean((1,2))]
 return x,cf[:63],fi,31 if ui==63 else ui,oi
def fresh(task):
 role,i=task;p=dst/'rows'/f'{role}_{i:03}.npz'
 if p.exists(): return
 root=r.m.s.m.root('wm16_'+role,i,r.m.s.CFG);truth=r.m.s.m.labels(root,r.m.s.CFG);cache={};rows=[]
 for c,obs,_ in r.v12.views(root,role):
  if c not in r.NORMAL+r.STRESS+r.OOD+r.MAIN[:2]:continue
  def repair(view):
   key=hashlib.sha256(b''.join(np.asarray(a[k]).tobytes() for a in view for k in ('gray','probability'))).digest()
   if key not in cache:cache[key]=r.m.narrow_pipeline(view,np.zeros(5,dtype=int),experts,base,repair=True,lazy=True)[0]
   return cache[key]
  old=repair(obs);co,_=r.canonical(obs,mu);can=repair(co)
  oc=r.v11.cheap_features(obs)[0];cc=r.v11.cheap_features(co)[0]
  raw=np.array([obs[j]['probability']>=.5 for _,j in r.m.s.CFG['data']['pair_indices']])
  f=np.r_[r.config_f1(old,raw,truth),r.config_f1(can,raw,truth)]
  xx,cf,fi,ui,oi=observation(oc,cc,old,can,raw,f)
  assert abs(cf[fi]-r.m.f1(r.apply_choice(old,raw,((fi>>np.arange(5))&1).astype(bool)),truth))<1e-12
  rows.append((c,xx,cf,fi,ui,oi))
 np.savez_compressed(p,cond=[a[0] for a in rows],x=[a[1] for a in rows],cf=[a[2] for a in rows],fi=[a[3] for a in rows],ui=[a[4] for a in rows],oi=[a[5] for a in rows],root_id=root['root_id'],seed=root['generator_seed'])
def training():
 rows=[]
 for ver in (14,15):
  for p in sorted((BASE/f'project_methods_v{ver}/mapscale/raw/train').glob('*.npz')):
   with np.load(p) as data:
    for c in r.MAIN[:2]+r.NORMAL:
     old,can,raw=[r.unpack(data[c+'__mask_'+k]) for k in ('old','canonical','raw')]
     x,f,fi,_,_=observation(data[c+'__cheap_old'],data[c+'__cheap_canonical'],old,can,raw,np.r_[data[c+'__config_f1_old'],data[c+'__config_f1_canonical']])
     rows.append((x,f,fi))
 x=np.stack([a[0] for a in rows]);f=np.stack([a[1] for a in rows]);fi=np.array([a[2] for a in rows]);full=f[np.arange(len(f)),fi];best=np.maximum(f[:,31],full);short=[]
 for _ in range(3):
  gain=np.maximum(f-best[:,None],0).mean(0);gain[short+ [31]]=-1;k=int(gain.argmax());short.append(k);best=np.maximum(best,f[:,k])
 def fit(target):return HGB(max_leaf_nodes=9,max_iter=75,l2_regularization=2,min_samples_leaf=24,random_state=291602).fit(x,target*100)
 return fit(f[:,31]-full),[fit(f[:,k]-full) for k in short],short
def evaluation(role,models,choice=None):
 pm,ms,short=models;paths=sorted((dst/'rows').glob(role+'_*.npz'));zs=[]
 for p in paths:
  with np.load(p) as a:zs.append({k:a[k] for k in a.files})
 xs=np.concatenate([s['x'] for s in zs]);f=np.concatenate([s['cf'] for s in zs]);fi,ui,oi=[np.concatenate([s[k] for s in zs]) for k in ('fi','ui','oi')];conds=np.concatenate([s['cond'] for s in zs]);ix=np.arange(len(f));values={'raw':f[:,31],'repair':f[:,0],'full19':f[ix,fi],'union':f[ix,ui],'v15':f[ix,oi]}
 rawgain=pm.predict(xs)/100;ex=np.stack([m.predict(xs)/100 for m in ms],axis=1);tables={}
 def grouped(value):return {c:value[conds==c] for c in sorted(set(conds))}
 def key_for(value):
  d=grouped(value);protect=all(d[k].mean()>=grouped(values['repair'])[k].mean()-.001 for k in r.MAIN[:2]);return (protect,np.mean([d[k].mean() for k in r.NORMAL+r.STRESS]))
 def option(k,param):
  if k=='simple':
   sense,th=param;return np.where(sense*xs[:,0]>th,f[:,31],values['full19'])
  th=param[0];use=rawgain>th;v0=np.where(use,f[:,31],values['full19'])
  if k=='pair':return v0
  arg=ex.argmax(1);gain=ex[ix,arg]-np.where(use,rawgain,0);return np.where(gain>param[1],f[ix,np.array(short)[arg]],v0)
 if choice is None:
  choice={};grid=[0,.002,.01]
  for k,opts in [('simple',[(s,float(t)) for s in (-1,1) for t in np.quantile(s*xs[:,0],np.linspace(0,1,11))]),('pair',[(m,) for m in grid]),('extra',[(m,n) for m in grid for n in grid])]:
   choice[k]=max(opts,key=lambda p:key_for(option(k,p)))
 for k,p in choice.items():values[k]=option(k,p)
 for k,val in values.items():
  g=grouped(val);means={c:a.mean() for c,a in g.items()};comp={}
  for ref in ('raw','full19','union'):
   h=grouped(values[ref]);d=np.mean([g[c]-h[c] for c in r.NORMAL+r.STRESS],axis=0);comp[ref]=[d.mean(),boot(d,[.01])[0]]
  protection=all(means[c]>=grouped(values['repair'])[c].mean()-.001 for c in r.MAIN[:2]);ood=all(means[c]>=grouped(values['raw'])[c].mean()-.001 for c in r.OOD if c in means)
  tables[k]={'id8':np.mean([means[c] for c in r.NORMAL+r.STRESS]),'conditions':means,'contrasts':comp,'legacy_ok':protection,'ood_ok':ood,'pass':protection and ood and all(a[1]>=0 for a in comp.values())}
 np.savez_compressed(dst/f'{role}_decisions.npz',conditions=conds,root=np.repeat(np.arange(len(zs)),[len(s['cond']) for s in zs]),**values)
 return choice,tables
if __name__=='__main__':
 (dst/'rows').mkdir(exist_ok=True);models=training();joblib.dump(models,dst/'models.joblib',compress=3)
 result={'short':models[2]};choice=None
 for role,n in [('development',32),('calibration',48),('confirmation',80)]:
  with mp.get_context('fork').Pool(int(os.environ.get('WM_MAP_WORKERS','4'))) as pool:
   for i,_ in enumerate(pool.imap_unordered(fresh,[(role,j) for j in range(n)])):
    if (i+1)%16==0:print(role,i+1,flush=True)
  choice,table=evaluation(role,models,choice);result[role]=table;result['fixed_choices']=choice;save(dst/'results.json',result)
 result['decisions']={k:all(result[s][k]['pass'] for s in ('calibration','confirmation')) for k in ['simple','pair','extra']};save(dst/'results.json',result)
