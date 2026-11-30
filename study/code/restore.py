"""Restore the exact historical archive trees used by the v0.16 drivers."""
import argparse, hashlib, json, re
from pathlib import Path
from zipfile import ZipFile
PARSER=argparse.ArgumentParser()
PARSER.add_argument('archives',type=Path)
PARSER.add_argument('baseline',type=Path)
a=PARSER.parse_args()
names=['v08_Experiments','v08_Frozen_References','v09_Experiments','v10_Experiments','v10_MAPSCALE_RawData','v11_Code_Models_Results','v11_MAPSCALE_Training_Data','v11_MAPSCALE_Confirmation_Data','v12_MAPSCALE_TwinResolve','v12_PhysicalCausal','v12_PrePlan','v13_Experiments','v14_Core_Experiments','v14_PrePlan_Experiments','v15_Experiments']
expected=json.loads((Path(__file__).resolve().parents[1]/"INPUT_SHA256.json").read_text())
receipts={}
for name in names:
 paths=list(a.archives.rglob('WorldMechanics_'+name+'*.zip'))
 if len(paths)!=1:raise FileNotFoundError(name)
 p=paths[0];ver=int(name[1:3]);dest=a.baseline/('frozen' if ver<=10 else '')
 with p.open('rb') as stream:checksum=hashlib.file_digest(stream,'sha256').hexdigest()
 if expected[p.name]!=checksum:raise ValueError('Archive SHA256 mismatch: '+p.name)
 with ZipFile(p) as z:
  for member in z.infolist():
   if not member.filename.startswith(f'project_methods_v{ver:02}/') or '..' in Path(member.filename).parts:continue
   z.extract(member,dest)
 receipts[p.name]=checksum
 print(name,flush=True)
(a.baseline/'sources.json').write_text(json.dumps(receipts,indent=2))
