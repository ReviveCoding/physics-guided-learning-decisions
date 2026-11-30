from wm_common import *
import joblib
from sklearn.ensemble import HistGradientBoostingClassifier

v=upstream('physical_causal')
src=v.HERE
dst=out('output')
v.HERE=dst
v.PID='WM16-OUTPUT-20261129'
v.setup_globals()
prov=v.provenance()
for p in src.rglob('*roots.npz'):
    with np.load(p) as d:
        if 'ids' in d:
            ids=d['ids'].astype(str).tolist();prov['ids'].update(ids);prov['keys'].update(i[:16] for i in ids)
pack=joblib.load(v.old.v08.REF/'results/models.joblib')['external']
def gen(role,n):
    d=v.draw_external('wm16_'+role,n,prov)
    pp,x,_=v.external_outputs(pack,d)
    return d,pp,x
def subset(d,ix):
    return {k:val[ix] for k,val in d.items() if isinstance(val,np.ndarray) and val.ndim>0 and len(val)==len(d['ids'])}
def fit(kind,n):
    d,pp,x=gen(kind,n)
    b,m,h=v.external_history_labels(pp,d)
    raw_margin=7-np.abs(pp['hgb']-d['truth']).max(-1)
    avoid=(raw_margin<0)&(m>=0)
    nroot=len(m)
    if kind=='enriched':
        rng=np.random.default_rng(291604)
        ix=[]
        for group in np.unique(d['groups']):
            group_ix=np.flatnonzero(d['groups']==group)
            flip=group_ix[(h|avoid)[group_ix].any(1)]
            rest=np.setdiff1d(group_ix,flip)
            weight=.15+np.exp(-np.minimum(abs(raw_margin[rest]),abs(m[rest])).min(1))
            assert len(flip)<480
            ix.extend(np.r_[flip,rng.choice(rest,480-len(flip),replace=False,p=weight/weight.sum())])
        ix=np.sort(ix)
    else:ix=np.arange(nroot)
    dd=subset(d,ix);subp={k:pp[k][ix] for k in ['hgb','raw_cap']}
    model,details=v.fit_external_gate(x[ix],subp,dd)
    xx=x[ix].reshape(-1,16)
    for label,y in [('harm',h[ix]),('avoid',avoid[ix])]:
        ys=y.ravel().astype(int)
        model[label]=HistGradientBoostingClassifier(max_iter=80,max_leaf_nodes=7,min_samples_leaf=45,l2_regularization=4,early_stopping=False,random_state=291641).fit(xx,ys) if len(np.unique(ys))==2 else float(ys.mean())
    details.update(pool_roots=nroot,used_roots=len(ix),avoid_histories=int(avoid[ix].sum()),pool_harm=int(h.sum()),pool_avoid=int(avoid.sum()))
    np.savez_compressed(dst/(kind+'_fit.npz'),ids=d['ids'],fit_indices=ix,margin=m,raw_margin=raw_margin,harm=h,avoid=avoid)
    print(kind,details,flush=True)
    return model,details
def prob(model,x):
    return np.full(len(x),model) if isinstance(model,float) else model.predict_proba(x)[:,1]
models={};fits={}
for kind,n in [('natural',480),('enriched',1280)]:
    models[kind],fits[kind]=fit(kind,n)
joblib.dump(models,dst/'models.joblib',compress=3)
frozen15=joblib.load(src/'external/models.joblib')
s15=json.loads((src/'external/results.json').read_text())['selection']
v12path=v.ROOT/'project_methods_v12/physical_causal/external'
frozen12=joblib.load(v12path/'models.joblib')
t12=json.loads((v12path/'results.json').read_text())['selection']['threshold']
stages={};selected={};primary=None
for role,n in [('development',160),('calibration',400),('confirmation',1600)]:
    d,pp,x=gen(role,n)
    raw,full=pp['hgb'],pp['raw_cap']
    xx=x.reshape(-1,16)
    controls={'raw':raw,'full':full,'frozen15':v.external_policy(frozen15,x,pp,s15['gain'],s15['margin'])[0],'frozen12':np.where((v.v12.root_scores(frozen12,x)>=t12)[...,None],full,raw)}
    arrays=dict(ids=d['ids'],groups=d['groups'],truth=d['truth'])
    def point(pred):
        q=v.v11.point(pred,pp,d);q['eligible']=v.v11.eligibility(q);return q
    for kind,model in models.items():
        shape=x.shape[:-1]
        b=model['benefit'].predict(xx).reshape(shape);m=model['margin_q10'].predict(xx).reshape(shape)
        harm=prob(model['harm'],xx).reshape(shape);avoid=prob(model['avoid'],xx).reshape(shape)
        for objective in ['old','transition']:
            arm=kind+'_'+objective
            def pred(g,t,r):
                take=(b>=g)&(m>=t)
                if objective=='transition':take &= (harm<=r)&(harm-avoid<=r/2)
                return np.where(take[...,None],full,raw)
            if role=='development':
                trials=[]
                for g in [0,.005,.02]:
                    for t in [-.5,0,.5]:
                        for r in ([.002,.01,.05] if objective=='transition' else [1.]):
                            p=pred(g,t,r);q=point(p);trials.append(dict(g=g,t=t,r=r,point=q))
                acceptable=[a for a in trials if a['point']['eligible']]
                selected[arm]=min(acceptable or trials,key=lambda a:(a['point']['root_harm']>0,a['point']['response_mae_a'],a['point']['root_harm']))
                save(dst/(arm+'_grid.json'),trials)
            s=selected[arm];controls[arm]=pred(s['g'],s['t'],s['r'])
    pts={k:point(p) for k,p in controls.items()}
    if role=='development':
        opts=['natural_transition','enriched_transition']
        primary=min(opts,key=lambda k:(not pts[k]['eligible'],pts[k]['root_harm']>0,pts[k]['response_mae_a']))
        save(dst/'selection.json',{'primary':primary,'arms':selected})
    for k,p in controls.items():arrays[k]=p
    np.savez_compressed(dst/(role+'.npz'),**arrays)
    stages[role]={'points':pts,'n':len(d['ids'])}
    if role=='confirmation':
        infer=v.v11.inferential(controls[primary],pp,d)
        strong={}
        for k in ['frozen12','frozen15','full']:
            err=v.ext.old.response_error
            strong[k]=v.old.v08.boot(err(controls[primary],d['truth'])-err(controls[k],d['truth']),d['groups'],('A','B'))
        stages[role].update(inference=infer,response_minus_control=strong)
    save(dst/(role+'.json'),stages[role])
    print(role,primary,pts[primary],flush=True)
test=stages['confirmation']
passed=stages['development']['points'][primary]['eligible'] and stages['calibration']['points'][primary]['eligible'] and test['inference']['combined_pass'] and test['response_minus_control']['frozen12']['one_sided_upper']<=0
save(dst/'results.json',dict(primary=primary,passed=passed,stages=stages,fit=fits,roles=prov['roles']))
