"""Repeat the complete study under a new output directory."""
import argparse,os,shutil,sys,subprocess
from pathlib import Path
parser=argparse.ArgumentParser()
parser.add_argument('archives',type=Path)
parser.add_argument('run_directory',type=Path)
args=parser.parse_args()
here=Path(__file__).resolve().parent
package=here.parent
work=args.run_directory.resolve()
if work.exists() and any(work.iterdir()):
    raise ValueError('Choose a new or empty run_directory to preserve the earlier evidence.')
work.mkdir(parents=True,exist_ok=True)
(work/'logs').mkdir()
archives=args.archives.resolve()
baseline=work/'baseline'
env=dict(os.environ,WM_BASE=str(baseline),WM_RUN_ROOT=str(work),PYTHONDONTWRITEBYTECODE='1')
for name in ['PROTOCOL.md','MAPSCALE_FOLLOWUP_PROTOCOL.md','protocol.sha256','followup.sha256']:
    shutil.copyfile(package/name,work/name)
def run(name,module,*arguments):
    print(name,flush=True)
    with (work/'logs'/(name+'.log')).open('w') as log:
        subprocess.run([sys.executable,str(here/(module+'.py')),*map(str,arguments)],env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
run('restore','restore',archives,baseline)
path=next(archives.rglob('WorldMechanics_v14_Core_Experiments_*.zip')).parent
run('baseline_replay','replay_v15',path)
for replica in range(3):run('preplan'+str(replica),'preplan',replica)
for name in ['mapscale','native','output','twin','map_guard','audit']:run(name,name)
