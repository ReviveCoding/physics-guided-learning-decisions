"""Run the archived verifier with its output and archive lookup relocated."""
from wm_common import *
import argparse,ast
p=argparse.ArgumentParser();p.add_argument('archive_directory',type=Path);args=p.parse_args()
verifier=BASE/'project_methods_v15/verification/verify.py'
script=verifier.read_text()
archive_names={
    'WorldMechanics_v14_Core_Experiments_2026-11-27.zip',
    'WorldMechanics_v14_PrePlan_Experiments_2026-11-27.zip',
}
legacy_paths=[]
for node in ast.walk(ast.parse(script)):
    if not (isinstance(node,ast.Call) and isinstance(node.func,ast.Name)
            and node.func.id=='Path' and len(node.args)==1):
        continue
    value=node.args[0]
    if isinstance(value,ast.Constant) and isinstance(value.value,str):
        candidate=Path(value.value)
        if candidate.is_absolute() and candidate.parent.name=='deliverables_v14':
            legacy_paths.append(candidate)
if (len(legacy_paths)!=2 or {path.name for path in legacy_paths}!=archive_names
        or len({path.parent for path in legacy_paths})!=1):
    raise ValueError('Archived verifier does not contain the expected v14 archive pair')
old_dir=str(legacy_paths[0].parent)
if script.count(old_dir)!=2:
    raise ValueError('Archived verifier archive-directory references are ambiguous')
output=out('baseline_replay')
script=script.replace(old_dir,str(args.archive_directory.resolve())).replace("OUT=Path(__file__).resolve().parent",f"OUT=Path({str(output)!r})")
script=script.replace("py_compile.compile(str(p),doraise=True)","compile(p.read_bytes(),str(p),'exec')")
exec(compile(script,str(verifier),'exec'),{'__name__':'__main__','__file__':str(verifier)})
