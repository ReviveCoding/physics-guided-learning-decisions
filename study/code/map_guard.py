from wm_common import *
import mapscale as m
import joblib,multiprocessing as mp
r=m.r
previous=m.dst
m.dst=dst=out('map_guard')
(dst/'rows').mkdir(exist_ok=True)
r.m.s.CFG.update(namespace='WM16_MAP_GUARD_20261129',experiment_id='WM16_MAPSCALE_GUARD')
views=r.v12.views
r.v12.views=lambda root,role:views(root,'confirmation')
choice=json.loads((previous/'results.json').read_text())['fixed_choices']
models=joblib.load(previous/'models.joblib')
stages={}
for role,n in [('calibration',48),('confirmation',80)]:
    with mp.get_context('fork').Pool(int(os.environ.get('WM_MAP_WORKERS','4'))) as pool:
        for i,_ in enumerate(pool.imap_unordered(m.fresh,[(role,j) for j in range(n)]),1):
            if i%16==0:print(role,i,flush=True)
    _,base=m.evaluation(role,models,choice)
    with np.load(dst/(role+'_decisions.npz')) as a:data=dict(a)
    ids=np.concatenate([np.load(p)['oi'] for p in sorted((dst/'rows').glob(role+'_*.npz'))])
    g=np.where(ids==31,data['raw'],data['extra'])
    cond=data['conditions']
    means={c:g[cond==c].mean() for c in np.unique(cond)}
    contrasts={}
    for k in ['raw','full19','union','v15','extra']:
        diff=np.mean([(g-data[k])[cond==c] for c in r.NORMAL+r.STRESS],0)
        contrasts[k]=[diff.mean(),boot(diff,[.01])[0]]
    ood=all(means[c]>=base['raw']['conditions'][c]-.001 for c in r.OOD)
    legacy=all(means[c]>=base['repair']['conditions'][c]-.001 for c in r.MAIN[:2])
    passed=ood and legacy and all(contrasts[k][1]>=0 for k in ('raw','full19','union','v15'))
    stages[role]=dict(id8=np.mean([means[c] for c in r.NORMAL+r.STRESS]),means=means,contrasts=contrasts,ood_ok=ood,legacy_ok=legacy,passed=passed,guard_share={c:(ids[cond==c]==31).mean() for c in means},controls=base)
    np.savez_compressed(dst/(role+'_guard.npz'),guard=g,fallback=ids==31)
    save(dst/'results.json',dict(stages=stages,passed=all(s['passed'] for s in stages.values())))
