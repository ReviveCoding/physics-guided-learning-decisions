import os,sys
from pathlib import Path
import importlib.util,json,hashlib,warnings
for key in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']: os.environ[key]='1'
sys.dont_write_bytecode=True
import numpy as np
from threadpoolctl import threadpool_limits
LIMIT=threadpool_limits(limits=1)
PACKAGE=Path(__file__).resolve().parents[1]
RUN_ROOT=Path(os.environ.get("WM_RUN_ROOT",str(PACKAGE))).resolve()
BASE=Path(os.environ.get('WM_BASE',str(RUN_ROOT.parent/'baseline'))).resolve()
def module(name,path):
 spec=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(spec);sys.modules[name]=mod;spec.loader.exec_module(mod);return mod
def upstream(branch):return module('wm15_'+branch,BASE/'project_methods_v15'/branch/'run.py')
def clean(v):
 if isinstance(v,dict):return {str(k):clean(a) for k,a in v.items()}
 if isinstance(v,(list,tuple)):return [clean(a) for a in v]
 if isinstance(v,np.ndarray):return clean(v.tolist())
 if isinstance(v,np.generic):return clean(v.item())
 if isinstance(v,float) and not np.isfinite(v):return None
 return v
def save(p,v):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(clean(v),allow_nan=False,indent=2));tmp.replace(p)
def out(branch):
 p=RUN_ROOT/'results'/branch;p.mkdir(exist_ok=True,parents=True);return p
def boot(d,q=(.025,.975),seed=2916,draws=4000):
 d=np.asarray(d);r=np.random.default_rng(seed);t=np.concatenate([d[r.integers(len(d),size=(100,len(d)))].mean(1) for _ in range(draws//100)]);return np.quantile(t,q)
