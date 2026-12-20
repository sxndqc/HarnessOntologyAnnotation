"""Run only the five requested model/condition pairs with the shared project slot cap."""
from pathlib import Path
import concurrent.futures, json, subprocess, sys, time, hashlib, fcntl
root=Path(__file__).resolve().parent
assert Path.cwd()==root
lock=Path('.runtime/selected.lock').open('a')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
assert json.loads(Path('.runtime/concurrency.json').read_text())['max_calls']==60
notes=Path('experiments/full-gpt-sol/reflection2/diff-n200/r3-git/notes.md')
assert hashlib.sha256(notes.read_bytes()).hexdigest()=='6462f99c84eeaa604c405f4c71e58c648291a5ab92281f2761afc31f19f54aff'
selected=json.loads(Path('selected_conditions.json').read_text())
docs=[d for d in json.loads(Path('materials/full/design.json').read_text())['docs'] if d.startswith('zh-')]
assert len(set(docs))==len(docs)==15
for exp in selected:
 t=Path('experiments',exp,'logs','selftest.log').read_text()
 assert 'SELFTEST PASSED' in t and 'PASS  system prompt by instructions_file' in t
def run(exp):
 folder=Path('experiments',exp)
 with (folder/'logs/cross-sol.log').open('a') as log:
  for label in 'p1r1 p2r1 p3r1 p1r2 p2r2 p3r2'.split():
   assert not Path('.runtime/STOPPED').exists()
   print(time.ctime(),exp,label,flush=True)
   subprocess.run([sys.executable,'-u','-B','run.py','--exp',exp,'--system',label[:2],'--run',label,'--conds',','.join(c['name'] for c in selected[exp]),'--docs',','.join(docs),'--jobs','60'],stdout=log,stderr=subprocess.STDOUT,check=True)
with concurrent.futures.ThreadPoolExecutor(3) as pool:
 jobs=[pool.submit(run,e) for e in selected]
 while not all(j.done() for j in jobs):
  print(time.ctime(),{e:len(list(Path('experiments',e,'runs').glob('*/*/*.umr'))) for e in selected},flush=True)
  concurrent.futures.wait(jobs,timeout=60)
 for j in jobs:j.result()
