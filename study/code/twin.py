from wm_common import *
import multiprocessing as mp
import joblib
v=upstream('twinresolve')
src=v.OUT
dst=out('twin')
v.HERE=dst
v.OUT=dst
v.NS=202611291605
v.COUNTS=dict(fit=128,development=64,calibration=64,confirmation=96)
v.ROLES={k:i for i,k in enumerate(v.COUNTS)}
v.setup()
A=list(v.ACTIONS)
def simulate(task):
    role,i=task
    d=v.v14.draw_root(task);future=d['main_y'].swapaxes(0,1)
    scores=[];features=[];policies=[]
    for seed in v.v14.SEEDS:
        plan=v.v14.one_plan((seed,v.P,d['x']))
        features.append(plan['features']);loss=[];plan_actions=[]
        for a in A:
            h=plan['teacher'][v.C] if a=='teacher' else plan[a]
            views=np.tile(h['views'],(32,1));actions=np.tile(h['actions'],(32,1))
            res=v.r.m.score(future,views,actions)
            loss.append(res[:,0]+v.P*res[:,1]+v.C*h['resources'][0]/8)
            mean=v.r.m.score(d['future_y'][None],views[:1],actions[:1])[0]
            assert np.isclose(loss[-1].mean(),mean[0]+v.P*mean[1]+v.C*h['resources'][0]/8,rtol=0,atol=1e-8)
            plan_actions.append(np.r_[h['views'],h['actions'],h['resources'][0]])
        scores.append(np.stack(loss,-1));policies.append(plan_actions)
    return d['seed_entropy'],features,scores,policies
def bank(role):
    dest=dst/(role+'_bank.npz')
    if dest.exists():
        with np.load(dest) as d:return d['x'],d['loss']
    rr=[]
    with mp.get_context('fork').Pool(int(os.environ.get('WM_WORKERS','5'))) as pool:
        for i,res in enumerate(pool.imap(simulate,[(role,k) for k in range(v.COUNTS[role])],1),1):
            rr.append(res)
            if i%16==0: print(role,i,flush=True)
    seeds,x,y,plans=map(np.array,zip(*rr));x=x.swapaxes(0,1);y=y.swapaxes(0,1)
    np.savez_compressed(dest,seeds=seeds,x=x,loss=y,plans=plans)
    return x,y
def estimates(loss):
    # Select comparisons most uncertain around the practical 0.001 unit cutoff.
    pilot=loss[:,:,:8]
    diff=np.stack([pilot[...,i]-pilot[...,j] for i,j in [(0,1),(0,2),(1,2)]],-1)
    center=np.abs(diff.mean(2))
    uncertainty=diff.std(2,ddof=1)/np.sqrt(8)
    priority=(uncertainty/(np.abs(center-.001)+.001)).max((0,2))
    extra=np.argsort(-priority,kind='stable')[:64]
    adaptive=pilot.mean(2);adaptive[:,extra]=loss[:,extra,:24].mean(2)
    save(dst/'allocation.json',dict(extra=extra,priority=priority,budget={'wide':2048,'deep':2048,'adaptive':2048},total_shared_fit_futures=4096))
    return {'wide':(np.arange(128),loss[:,:,:16].mean(2)),'deep':(np.arange(64),loss[:,:64].mean(2)),'adaptive':(np.arange(128),adaptive)}
def take(scores,choice):return np.take_along_axis(scores,choice[...,None],-1)[...,0]
def choose(score,constant,margin):
    proposed=score.argmin(-1)
    return np.where(score[...,constant]-take(score,proposed)>margin,proposed,constant)
def metrics(ll,choice,constant):
    actual=take(ll,choice)
    cs={}
    for i,a in enumerate(A):
        diff=actual-ll[...,i];rep=diff.mean(1)
        cs[a]=dict(delta=diff.mean(),upper=boot(diff.mean(0),(.9916666666666667,),seed=291650)[0],improved_checkpoints=int((rep<0).sum()),checkpoint_deltas=rep)
    return dict(mean=actual.mean(),contrasts=cs,counts=np.bincount(choice.ravel(),minlength=3),
                versus_preselected=cs[A[constant]]['delta'],pass_simultaneous=all(c['upper']<0 and c['improved_checkpoints']>=2 for c in cs.values()))
x,loss=bank('fit');fits={}
for name,(ix,avg) in estimates(loss).items():
    rel=avg-avg[...,:1]
    for dims in [20,36]:
        fits[f'{name}_{dims}']=v.method.fit_ridge(x[:,ix,:dims],rel)
constant=int(np.argmin(loss[:,:,:16].mean((0,1,2))))
joblib.dump(fits,dst/'models.joblib',compress=3)
old=joblib.load(src/'models.joblib')
selected={};primary=None;stages={}
for role in ['development','calibration','confirmation']:
    x,loss=bank(role);ll=loss.mean(2);arrays={};points={}
    for arm,model in fits.items():
        s=v.method.prediction(model,x)
        if role=='development':
            trials=[]
            for m in v.MARGINS:
                choice=choose(s,constant,m);trials.append((take(ll,choice).mean(),-m))
            selected[arm]=-min(trials)[1]
        choice=choose(s,constant,selected[arm]);arrays[arm]=choice;points[arm]=metrics(ll,choice,constant)
    if role=='development':
        primary=min(points,key=lambda k:(points[k]['mean'],k))
        save(dst/'selection.json',dict(primary=primary,margins=selected,constant=A[constant]))
    choice,_=v.predict(old,x,'geo_residual');arrays['v15']=choice;points['v15']=metrics(ll,choice,constant)
    for i,a in enumerate(A):
        choice=np.full(ll.shape[:2],i);arrays[a]=choice;points[a]=metrics(ll,choice,constant)
    a,b=loss[:,:,:16].mean(2),loss[:,:,16:].mean(2)
    oracle=a.argmin(-1);pc=arrays[primary]
    stages[role]=dict(points=points,split_oracle_choice_agreement=(oracle==b.argmin(-1)).mean(),first_half_oracle=take(a,oracle).mean(),same_oracle_on_second=take(b,oracle).mean(),
                      oracle_optimism=(take(b,oracle)-take(a,oracle)).mean(),primary_split_delta=[(take(h,pc)-h[...,constant]).mean() for h in (a,b)],
                      primary_minus_v15=metrics(np.stack([take(ll,arrays['v15']),take(ll,pc),take(ll,pc)],-1),np.ones_like(pc),0)['contrasts'][A[0]])
    np.savez_compressed(dst/(role+'_decisions.npz'),**arrays)
    save(dst/(role+'.json'),stages[role]);print(role,primary,points[primary],flush=True)
passed=all(s['points'][primary]['pass_simultaneous'] for s in stages.values()) and stages['confirmation']['points'][primary]['versus_preselected']<-.001
save(dst/'results.json',dict(stages=stages,selected=primary,margins=selected,constant=A[constant],pass_gate=passed,actions=A))
