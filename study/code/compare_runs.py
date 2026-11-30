"""Compare arrays and decision records for two full deterministic replays."""
import argparse,json
from pathlib import Path
import numpy as np
parser=argparse.ArgumentParser()
parser.add_argument('original',type=Path)
parser.add_argument('repeat',type=Path)
parser.add_argument('receipt',type=Path)
args=parser.parse_args()
first=args.original/'results';second=args.repeat/'results'
keys=['preplan/rep0.json','preplan/rep1.json','preplan/rep2.json','mapscale/results.json','native/results.json','output/results.json','twin/results.json','map_guard/results.json','diagnostics.json','v16_audit.json','baseline_replay/INTEGRATED_QA.json']
mismatches=[];count=0
for key in keys:
    if json.loads((first/key).read_bytes())!=json.loads((second/key).read_bytes()):mismatches.append(key)
files=sorted(p.relative_to(first) for p in first.rglob('*.npz'))
other=sorted(p.relative_to(second) for p in second.rglob('*.npz'))
if files!=other:mismatches.append('array file list')
for key in files:
    with np.load(first/key,allow_pickle=False) as a,np.load(second/key,allow_pickle=False) as b:
        if set(a.files)!=set(b.files):mismatches.append(str(key)+': field list');continue
        for field in a.files:
            l=a[field];r=b[field];count+=1
            if l.dtype.kind in 'fc' and r.dtype.kind in 'fc':
                same=np.array_equal(l,r,equal_nan=True)
            else:
                same=np.array_equal(l,r)
            if l.dtype!=r.dtype or not same:mismatches.append(str(key)+': '+field)
result=dict(result_jsons=len(keys),array_files=len(files),arrays=count,mismatches=mismatches,passed=not mismatches)
args.receipt.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
if mismatches:raise SystemExit(1)
