from wm_common import *
import joblib
from sklearn.ensemble import HistGradientBoostingRegressor

v=upstream('physical_causal')
src=v.HERE
dst=out('native')
v.HERE=dst
v.PID='WM16-NATIVE-20261129'
v.setup_globals()
prov=v.provenance()
for path in src.rglob('*roots.npz'):
    with np.load(path) as data:
        if 'ids' in data:
            ids=data['ids'].astype(str).tolist()
            prov['ids'].update(ids)
            prov['keys'].update(i[:16] for i in ids)
pack=joblib.load(v.old.V09/'results/models.joblib')['native']
routers=joblib.load(src/'native/models.joblib')
locked=json.loads((src/'native/development.json').read_text())
def prepare(d):
    z,o=v.native_frozen_outputs(pack,d)
    routes={}
    for k in routers:
        s=locked[k]['selection']
        routes[k]=v.route_native(routers[k],z,o,s['null_limit'],s['gain_margin'])
    ordinary,idx,pe,pn,_=routes['output']
    hybrid=ordinary.copy()
    hybrid[:,:,:,2]=routes['hidden'][0][:,:,:,2]
    protected=o['protected_output'][:,:,:,3]
    disagreement=np.abs(protected-ordinary[:,:,:,3]).reshape(len(idx),-1)
    stats=np.c_[disagreement.mean(1),disagreement.std(1),disagreement.max(1)]
    feat=np.c_[v.native_root_command_base(z)[:,3,:],stats,pn[:,3,:],pe[:,3,:]]
    base32=z['bp'][...,3][:,v.NULL,:]
    target=np.abs(ordinary[...,3][:,v.NULL,:]-base32).max((1,2))-np.abs(protected[:,v.NULL,:]-base32).max((1,2))
    return z,ordinary,hybrid,protected,feat,stats[:,0],target
with np.load(src/'native/v15_training_roots.npz') as d:
    *_,feat,_,target=prepare(d)
model=HistGradientBoostingRegressor(max_iter=70,max_leaf_nodes=7,min_samples_leaf=22,l2_regularization=2,early_stopping=False,random_state=291603).fit(feat,target)
joblib.dump(model,dst/'model.joblib',compress=3)
stages={};cuts={}
for ri,(role,n) in enumerate([('development',192),('calibration',384),('confirmation',512)]):
    d=v.draw_native('wm16_'+role,n,prov)
    z,ordinary,hybrid,protected,feat,simple,_=prepare(d)
    base=v.native_point(ordinary,z)
    shrink=hybrid.copy()
    shrink[:,:,:,3]=z['bp'][:,:,:,3]+.875*(hybrid[:,:,:,3]-z['bp'][:,:,:,3])
    preds={'output':ordinary,'hybrid':hybrid,'shrink':shrink}
    arrays={'ids':d['ids'],'bp':z['bp'],'truth':z['y']}
    seed=291630+ri
    for name,score in [('learned',model.predict(feat)),('simple',simple)]:
        def apply(t):
            p=hybrid.copy(); take=score>=t
            p[take,:,:,3]=protected[take]
            return p
        if role=='development':
            trials=[]
            for fraction in [.05,.1,.2,.35,.5,1.]:
                t=np.quantile(score,1-fraction)
                st=v.bootstrap_native(v.native_point(apply(t),z),base,seed=seed)
                trials.append(dict(st,threshold=t,fraction=fraction))
            safe=[s for s in trials if s['identity_upper_99']<=.1]
            cuts[name]=min(safe,key=lambda s:s['effect_diff_mean']) if safe else min(trials,key=lambda s:(s['identity_upper_99'],s['effect_diff_mean']))
            save(dst/(name+'_dev_grid.json'),trials)
        t=cuts[name]['threshold']
        arrays[name+'_switched']=score>=t
        arrays[name+'_score']=score
        preds[name]=apply(t)
    stages[role]={}
    for k,p in preds.items():
        pt=v.native_point(p,z);b=v.bootstrap_native(pt,base,seed)
        stages[role][k]=dict({a:b for a,b in pt.items() if a!='metrics'},**b)
        stages[role][k]['pass']=b['effect_diff_upper_99']<-.02 and b['identity_upper_99']<=.1
        arrays[k+'_prediction']=p
        arrays[k+'_effect']=pt['metrics']['effect']
        arrays[k+'_identity']=pt['metrics']['identity_cells_commands']
    np.savez_compressed(dst/(role+'.npz'),**arrays)
    print(role,stages[role]['learned'],flush=True)
save(dst/'results.json',{'selected':cuts,'stages':stages,'pass':all(stages[s]['learned']['pass'] for s in ('calibration','confirmation')),'source_fit_roots':len(target),'roles':prov['roles']})
