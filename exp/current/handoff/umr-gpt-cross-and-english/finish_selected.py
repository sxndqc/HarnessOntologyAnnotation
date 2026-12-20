from pathlib import Path
from collections import Counter
from datetime import datetime
from zoneinfo import ZoneInfo
import json,zipfile,hashlib
def read(p):return json.loads(Path(p).read_text())
notes=Path('experiments/full-gpt-sol/reflection2/diff-n200/r3-git/notes.md')
assert hashlib.sha256(notes.read_bytes()).hexdigest()=='6462f99c84eeaa604c405f4c71e58c648291a5ab92281f2761afc31f19f54aff'
with zipfile.ZipFile('../../umr-codex-cross.zip') as z:
 for n in z.namelist():
  f=Path(*Path(n).parts[1:])
  if not n.endswith('/') and (str(f).startswith(('materials/','resources/','prompts/')) or f.name in ('config.json','notes.md')):
   assert f.read_bytes()==z.read(n),n
def stamp(t):return datetime.fromtimestamp(t,ZoneInfo('America/New_York')).isoformat(timespec='seconds')
runs='p1r1 p2r1 p3r1 p1r2 p2r2 p3r2'.split()
es=[json.loads(l) for l in Path('.runtime/calls.jsonl').read_text().splitlines()];es=sorted((e for e in es if not e.get('diagnostic')),key=lambda e:e['t'])
live=set();peak=0
for e in es:
 if e['event']=='start':live.add(e['id'])
 else:live.remove(e['id'])
 peak=max(peak,len(live))
assert not live and peak<=60
zh=[d for d in read('materials/full/design.json')['docs'] if d.startswith('zh-')]
en=read('materials/test-en/design.json');selected=read('selected_conditions.json')
for m in ('sol','terra','luna'):selected['test-en-'+m]=en['conditions']
rows=[];issues=[];files=[];total=0;methods=Counter()
for exp,conds in selected.items():
 p=Path('experiments')/exp;model=read(p/'config.json')['model'];english=exp.startswith('test-en-');docs=en['docs'] if english else zh
 files.append(p/'config.json');files.extend(x for x in (p/'logs').glob('*.log') if x.name!='selftest.log')
 expected=set()
 for c in conds:
  results=Counter()
  for run in runs:
   for doc in docs:
    b=p/'runs'/c['name']/run/doc;expected.add(b)
    failed=b.with_suffix('.failed.json')
    if failed.exists():
     assert not b.with_suffix('.umr').exists()
     results['failed']+=1;issues.append([str(b),'failed']);continue
    meta=read(b.with_suffix('.meta.json'));assert all(b.with_suffix(e).stat().st_size>0 for e in ['.umr','.raw.txt'])
    assert (meta['model'],meta['doc'],meta['condition'],meta['run'],meta['effort'])==(model,doc,c['name'],run,'medium')
    results['done']+=1
    if meta.get('problem'):results['flagged']+=1;issues.append([str(b),meta['problem']])
    log=b.with_suffix('.calls.jsonl')
    if log.exists():
     for l in log.read_text().splitlines():
      tool=json.loads(l)['tool'];assert tool in c.get('tools',[]);methods[tool]+=1
  rows.append([exp,c['name'],results['done'],results['flagged'],results['failed']])
 total+=len(expected)
 for f in p.glob('runs/*/*/*'):
  assert f.parent/f.name.split('.')[0] in expected and f.name.endswith(('.raw.txt','.umr','.meta.json','.calls.jsonl','.failed.json')),f
  files.append(f)
assert total==576
summary={'start':stamp(es[0]['t']),'finish':stamp(es[-1]['t']),'peak':peak,'attempts':sum(e['event']=='start' for e in es),'call_errors':sum(bool(e.get('error')) for e in es),'tool_counts':dict(methods),'rows':rows,'issues':issues}
Path('validation.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
report=f"""# Chinese cross-model notes and English test supplement

The 15 Chinese test documents were evaluated with Sol's diff-n200/r3-git notes, selected by the highest previous Sol test mean (45.1 ± 0.8 over six runs). These comparisons reuse the selection set. The chosen notes were absent from the eight supplied sets and were copied verbatim from the verified original archive. SHA-256 {hashlib.sha256(notes.read_bytes()).hexdigest()}. Terra and Luna used the notes alone and with fixed Chinese examples. Sol used the combination only. The combination adds the unchanged examples before the notes. Both use the specification, PropBank and guideline search.

The English supplement uses en-0000 (100 sentences, words only) and seven conditions through fixed examples. No training documents were evaluated. Retrieval and gold search were excluded. The earlier runs cover en-0005, en-0006 and en-0008. All 29 sentences of en-0007 match en-0005 after whitespace normalization. No new reflection or gold scoring was performed.

Models were gpt-6.2-sol, gpt-6.1-terra and gpt-6-luna with medium effort and instructions_file. Subscription CLI 0.178.0-alpha.5 differs from 0.174.0-alpha.17 in the original campaign. The previous session failed before annotation. The user signed in again. The CLI wrapper event format was adapted before launch. Offline isolation checks and all three live selftests passed. The last two Terra batches ran concurrently with a delayed request, using per-batch locks and the same global cap to avoid overlapping work. The first campaign's retry and completeness rules were retained. A flagged answer is included in the answer count. Detailed exceptions are in validation.json.

Started {summary['start']}. Last call ended {summary['finish']}. Shared cap 60, observed peak {peak}. There were {summary['attempts']} annotation attempts and {summary['call_errors']} call errors, excluding diagnostics.

| Experiment | Condition | Answers | Flagged | Failed |
|---|---|---:|---:|---:|
"""+'\n'.join('| '+' | '.join(map(str,r))+' |' for r in rows)+'\n'
Path('CROSS_NOTES_REPORT.md').write_text(report)
Path('CHANGES.md').write_text('''# Changes

The user narrowed the supplied eight conditions to one prior best set and added a fixed-example comparison on three models. selected_conditions.json and run.py implement this scope, using the original campaign answer checks. run_selected.py and run_test_en.py coordinate the runs. run_clean_en.py is the original runner. materials/test-en contains the English design, blind input and fixed examples. experiments/test-en-* contain configs, logs and outputs. experiments/full-gpt-* contain the Chinese logs and outputs and the additional unchanged Sol notes. Unused offline training-input preparations were excluded from all runs and packaging.

local_exec.py resolves the bundled CLI in Terminal. lib/harness_codex.py recognizes only the minimal exec/wait wrapper event format when tools are enabled, retaining the underlying UMR allowlist. The virtual environment is shared with the parent project. Login, runtime files, diagnostics and caches are project-local and excluded. finish_selected.py verifies results and creates validation.json, CROSS_NOTES_REPORT.md and the archive.
''')
files+=[notes]+[Path(n) for n in ['selected_conditions.json','materials/full/design.json','materials/full/prepared/fewshot/fixed-zh.md','run.py','run_clean_en.py','run_selected.py','run_test_en.py','lib/harness_codex.py','lib/local_runtime.py','local_exec.py','validation.json','CROSS_NOTES_REPORT.md','CHANGES.md','finish_selected.py']]
files.extend(p for p in Path('materials/test-en').rglob('*') if p.is_file())
out=Path('umr-gpt-cross-and-english.zip')
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files:
  assert not f.is_symlink() and f.name!='auth.json' and '.runtime' not in f.parts
  z.write(f)
with zipfile.ZipFile(out) as z:
 assert len(z.namelist())==len(set(z.namelist())) and z.testzip() is None
 assert all(z.read(str(f))==f.read_bytes() for f in files)
print(summary['start'],summary['finish'],peak,summary['attempts'],summary['call_errors'],len(issues),out.stat().st_size)
for exp in selected:print(exp,[sum(r[i] for r in rows if r[0]==exp) for i in [2,3,4]])
