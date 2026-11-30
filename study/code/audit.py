"""Independent replay of metrics from saved root-level decisions; no model refitting."""
from wm_common import *
from scipy.stats import beta
from itertools import chain

root=RUN_ROOT/'results'; checks={};diag={}
def read(p):return json.loads(p.read_text())
def chk(k,v):
    checks[k]=bool(v)
def eq(a,b):return np.allclose(a,b,atol=1e-10,rtol=1e-10)
for f in ['protocol','followup']:
    digest,path=(RUN_ROOT/(f+'.sha256')).read_text().split()
    chk(f+' digest',hashlib.sha256((RUN_ROOT/Path(path).name).read_bytes()).hexdigest()==digest)
baseqa=read(root/'baseline_replay/INTEGRATED_QA.json')
chk('v15 frozen original QA',baseqa['pass'] and baseqa['summary']['passed']==47)
# PrePlan progress is three seconds times 8, 4, 2, or 0 m/s.
progress=np.array([24.,12.,6.,0.])
seen=[];diag['preplan']={};passed=[]
for i in range(3):
    path=root/'preplan';manifest=read(path/f'manifest{i}.json')
    seen.extend(chain.from_iterable(row['root_source_seeds'] for row in manifest.values()))
    stats=read(path/f'rep{i}.json')
    for role in ['development','calibration','confirmation']:
        with np.load(path/f'{role}_{i}.npz') as d:
            base=d['ordinary'];truth=d['truth'];ix=np.arange(len(base));eligible=truth[ix,base]>=0
            safe_best=np.where(truth>=0,progress,0).max(1)
            opp=eligible&(safe_best>progress[base]);adj=d['adjacent']
            branch={}
            for k,reported in stats[role].items():
                c=d[k];g=progress[c]-progress[base];safe=truth[ix,c]>=0;chg=c!=base
                summary=[g.mean(),np.sum(~safe&eligible),np.sum(opp&safe&(g>0)),opp.sum(),chg.sum(),np.where(chg,np.maximum(0,safe_best-progress[base]),0).mean()]
                chk(f'preplan {i} {role} {k} outcomes',eq(summary,[reported[n] for n in ['gain','new_unsafe','captured','opportunities','changes','headroom']]))
                full=d['full'];same=c==base
                branch[k]=dict(adjacent_reachable=int((opp&(truth[ix,adj]>=0)&(base>0)).sum()),unchanged_roots=int(same.sum()),unchanged_gain=0.,uncaptured_on_unchanged=int((opp&same).sum()),versus_full_m=(progress[c]-progress[full]).mean())
            if role=='confirmation':
                diag['preplan'][i]=branch
                q=stats[role]['learned'];passed.append(q['gain']>0 and q['headroom']>=.05 and q['new_unsafe']==0)
chk('preplan all distinct roots',len(seen)==len(set(seen))==23040)
hist=set()
for manifest in BASE.rglob('*manifest*.json'):
    if 'preplan' not in manifest.parts:continue
    def visit(q):
        if isinstance(q,dict):
            hist.update(q.get('root_source_seeds',[]))
            for k,u in q.items():
                if isinstance(u,(list,dict)) and k!='root_source_seeds':visit(u)
        elif isinstance(q,list):
            for u in q:
                if isinstance(u,(list,dict)):visit(u)
    visit(read(manifest))
archive=RUN_ROOT/'historical_registry.npz'
if not hist and archive.exists():
    with np.load(archive) as registry:hist=set(registry['preplan'].tolist())
chk('preplan no historical seed overlap',bool(hist) and not set(seen)&hist)
diag['preplan_pass']=all(passed)
ids=[];seeds=[];histmap=set()
for p in BASE.rglob('planned_root_manifest.json'):
    if 'mapscale' in p.parts:
        obj=read(p)
        if isinstance(obj,list):histmap.update(v['generator_seed'] for v in obj if isinstance(v,dict) and 'generator_seed' in v)
if not histmap and archive.exists():
    with np.load(archive) as registry:histmap=set(registry['mapscale'].tolist())
if not archive.exists() and hist and histmap:
    np.savez_compressed(archive,preplan=np.array(sorted(hist),dtype='int64'),mapscale=np.array(sorted(histmap),dtype='int64'))
for b in ['mapscale','map_guard']:
    path=root/b;record=read(path/'results.json');gates=[]
    for role in (['development','calibration','confirmation'] if b=='mapscale' else ['calibration','confirmation']):
        with np.load(path/(role+'_decisions.npz')) as p:d=dict(p)
        for p in sorted((path/'rows').glob(role+'_*.npz')):
            with np.load(p) as z:ids.append(str(z['root_id']));seeds.append(int(z['seed']))
        cond=d['conditions'];names=sorted(set(cond))
        id8=[c for c in names if c.startswith(('normal','periodic_id'))]
        chk(f'{b} {role} paired roots',len(id8)==8 and all(np.array_equal(d['root'][cond==c],d['root'][cond==names[0]]) for c in names))
        rows=record[role] if b=='mapscale' else record['stages'][role]['controls']
        for k,q in rows.items():
            a=d[k];means={c:a[cond==c].mean() for c in names}
            chk(f'{b} {role} {k} F1 means',eq(q['id8'],np.mean([means[c] for c in id8])) and all(eq(q['conditions'][c],means[c]) for c in names))
            delta=lambda ref:np.stack([(a-d[ref])[cond==c] for c in id8]).mean(0)
            chk(f'{b} {role} {k} bounds',all(eq([delta(ref).mean(),boot(delta(ref),[.01])[0]],v) for ref,v in q['contrasts'].items()))
        if b=='map_guard':
            s=record['stages'][role]
            with np.load(path/(role+'_guard.npz')) as z:a=z['guard'];fallback=z['fallback']
            chk(f'{b} {role} observable guard',np.array_equal(a,np.where(fallback,d['raw'],d['extra'])))
            ds={k:np.stack([(a-d[k])[cond==c] for c in id8]).mean(0) for k in ('raw','union','full19','v15')}
            protected=all((a-d['repair'])[cond==c].mean()>=-.001 for c in names if c.startswith('legacy'))
            ood=all((a-d['raw'])[cond==c].mean()>=-.001 for c in names if 'ood' in c)
            verdict=protected and ood and all(boot(t,[.01])[0]>=0 for t in ds.values());gates.append(verdict)
            chk(f'{b} {role} joint verdict',verdict==s['passed'])
    if b=='map_guard':chk('followup verdict',all(gates)==record['passed'])
chk('map all fresh seeds and IDs',len(ids)==len(set(ids))==len(set(seeds))==288 and bool(histmap) and not set(seeds)&histmap)
physical_ids=[]
for b in ['native','output']:
    path=root/b;res=read(path/'results.json');chk(b+' registered disjoint roots',all(r['overlap']==0 for r in res['roles']))
    for file in (path/('native' if b=='native' else 'external')).glob('*roots.npz'):
        with np.load(file) as z:physical_ids.extend(z['ids'].astype(str))
    for ri,role in enumerate(['development','calibration','confirmation']):
        with np.load(path/(role+'.npz')) as data:d=dict(data)
        if b=='native':
            e={};iden={};t=d['truth'];bp=d['bp']
            for arm,q in res['stages'][role].items():
                p=d[arm+'_prediction']
                e[arm]=np.abs((p-bp)-(t[:,:,::-1]-t))[:,4:].mean((1,2,3));iden[arm]=np.abs(p-bp)[:,:4].mean(2)
                chk(f'native {role} {arm} from predictions',eq(e[arm],d[arm+'_effect']) and eq(iden[arm],d[arm+'_identity']) and eq(e[arm].mean(),q['effect_mae']))
            rr=np.random.default_rng(291630+ri);idx=rr.integers(len(bp),size=(2000,len(bp)));q=res['stages'][role]['learned']
            bo=np.quantile((e['learned']-e['output'])[idx].mean(1),.99);bi=np.quantile(iden['learned'][idx].mean(1).max((1,2)),.99)
            chk(f'native {role} paired and joint bounds',eq([bo,bi],[q['effect_diff_upper_99'],q['identity_upper_99']]))
            if role=='confirmation':diag['native_commands']={k:np.abs((d[k+'_prediction']-bp)-(t[:,:,::-1]-t))[:,4:].mean((0,1,2)) for k in ['output','hybrid','learned']}
        else:
            g=d['groups'];y=d['truth'];ab=np.isin(g,['A','B'])
            def resp(p):return (p[:,1,3]-p[:,1,0])-(p[:,0,3]-p[:,0,0])
            def err(p):return abs(resp(p)-resp(y))
            def event(p):return abs(p-y).max((1,2))>7
            raw=d['raw'];before=event(raw);points=res['stages'][role]['points']
            for k,q in points.items():
                p=d[k];after=event(p)
                chk(f'output {role} {k} outcomes',eq([err(p)[ab].mean(),((p-y)**2-(raw-y)**2).mean(),(after&~before).sum(),(~after&before).sum()],[q[j] for j in ['response_mae_a','mse_delta_a2','root_harm','root_avoid']]))
            if role=='confirmation':
                primary=d[res['primary']];after=event(primary);upper=[]
                for label in np.unique(g):
                    ix=g==label;n=ix.sum();h=(ix&after&~before).sum();a=(ix&~after&before).sum()
                    upper.append(beta.ppf(.995,h+1,n-h)-(beta.ppf(.005,a,n-a+1) if a else 0))
                inference=res['stages'][role]['inference']
                chk('output exact tail upper',eq(np.mean(upper),inference['tail']['conservative_one_sided_95_upper']))
                chk('output strong baseline difference',eq((err(primary)-err(d['frozen12']))[ab].mean(),res['stages'][role]['response_minus_control']['frozen12']['estimate']))
chk('physical IDs disjoint across both branches',len(set(physical_ids))==len(physical_ids)==20688)
path=root/'twin';res=read(path/'results.json');seedrows=[]
alloc=read(path/'allocation.json')
chk('twin adaptive budget',len(set(alloc['extra']))==64 and 128*8+len(alloc['extra'])*16==128*16==64*32)
for role in ['fit','development','calibration','confirmation']:
    with np.load(path/(role+'_bank.npz')) as z:seedrows.extend(map(tuple,z['seeds']));loss=z['loss']
    if role=='fit':continue
    with np.load(path/(role+'_decisions.npz')) as choices:
        ll=loss.mean(2);primary=res['selected'];cs=res['stages'][role]['points'];pick=lambda l,c:np.take_along_axis(l,c[...,None],axis=-1)[...,0]
        for k,s in cs.items():
            val=pick(ll,choices[k])
            chk(f'twin {role} {k} net and all contrasts',eq(val.mean(),s['mean']) and all(eq((val-ll[...,i]).mean(),s['contrasts'][a]['delta']) and ((val-ll[...,i]).mean(1)<0).sum()==s['contrasts'][a]['improved_checkpoints'] for i,a in enumerate(res['actions'])))
        a,b=loss[:,:,:16].mean(2),loss[:,:,16:].mean(2)
        diag.setdefault('twin_symmetric_optimism',{})[role]=.5*((pick(b,a.argmin(-1))-a.min(-1)).mean()+(pick(a,b.argmin(-1))-b.min(-1)).mean())
        s=cs[primary];v=pick(ll,choices[primary])
        chk(f'twin {role} primary bounds',all(eq(boot((v-ll[...,i]).mean(0),[1-.05/6],seed=291650)[0],s['contrasts'][a]['upper']) for i,a in enumerate(res['actions'])))
chk('twin fresh seeds',len(set(seedrows))==len(seedrows)==352)
save(root/'diagnostics.json',diag)
save(root/'v16_audit.json',{'passed':all(checks.values()),'n':len(checks),'failures':[k for k,v in checks.items() if not v],'checks':checks})
print('v16 audit',sum(checks.values()),'/',len(checks),[k for k,v in checks.items() if not v],flush=True)
if not all(checks.values()):sys.exit(1)
