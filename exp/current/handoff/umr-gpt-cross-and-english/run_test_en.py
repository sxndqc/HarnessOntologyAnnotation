from pathlib import Path
import concurrent.futures,fcntl,json,subprocess,sys
lock=Path('.runtime/test-en.lock').open('a')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
d=json.loads(Path('materials/test-en/design.json').read_text())
assert d['docs']==['en-0000']
names=[c['name'] for c in d['conditions']]
assert names==['g0-oneline','g1-spec','g2-full-ctx','g3-search','g3-search-guide','l1-propbank','d1-fewshot-fixed']
assert all(c.get('extra') in (None,'fewshot-fixed') and set(c.get('tools',[]))<={'search_guidelines','propbank_lookup'} for c in d['conditions'])
assert json.loads(Path('.runtime/concurrency.json').read_text())['max_calls']==60
def batch(pair):
 model,label=pair
 assert 'SELFTEST PASSED' in Path('experiments/full-gpt-'+model+'/logs/selftest.log').read_text()
 exp='test-en-'+model
 assert json.loads(Path('experiments',exp,'config.json').read_text())['materials']=='test-en'
 with Path('experiments',exp,'logs',label+'.log').open('a') as log:
  subprocess.run([sys.executable,'-B','-u','run_clean_en.py','--exp',exp,'--conds',','.join(names),'--docs','en-0000','--run',label,'--system',label[:2],'--jobs','6'],stdout=log,stderr=subprocess.STDOUT,check=True)
with concurrent.futures.ThreadPoolExecutor(10) as pool:
 list(pool.map(batch,[(model,label) for label in 'p1r1 p2r1 p3r1 p1r2 p2r2 p3r2'.split() for model in ['sol','terra','luna']]))
