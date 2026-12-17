import glob,re,sys,json
X='/tmp/claude-0/s/305093872796/scratchpad/gdl/x/experiments/'
E={'sonnet':'experiments/full-sonnet','haiku':'experiments/full-haiku','sol':X+'full-gpt-sol','terra':X+'full-gpt-terra','luna':X+'full-gpt-luna'}
M=[('individual-person',r'/ individual-person\b'),('but-91',r'/ but-91\b'),('contrast-91',r'/ contrast-91\b'),('identity-91',r'/ identity-91\b'),(':unit',r':unit\b'),('truth-value',r'/ truth-value\b'),
   ('have-org-role-91',r'/ have-org-role-91\b'),('have-org-role-92',r'/ have-org-role-92\b'),('sense -00',r'/ [^\s()]+-00\b'),(':aspect process',r':aspect process\b'),(':aspect activity',r':aspect activity\b'),(':aspect habitual',r':aspect habitual\b'),
   ('graph :modal-strength',r':modal-strength\b'),('have-degree-91',r'/ have-degree-91\b')]
def split(t):
    g=[];d=[]
    for blk in re.split(r'(?m)^# ::\s*snt',t)[1:]:
        a=blk.split('# document level annotation:'); b=a[0].split('# sentence level graph:')
        g.append(b[1].split('# alignment:')[0] if len(b)>1 else ''); d.append(a[1] if len(a)>1 else '')
    return '\n'.join(g),'\n'.join(d)
def count(files):
    c={k:0 for k,_ in M}; c.update({'temporal triples':0,'modal triples':0,'coref triples':0})
    for f in files:
        g,d=split(open(f,encoding='utf-8').read())
        for k,p in M: c[k]+=len(re.findall(p,g))
        for sec,k in (('temporal','temporal triples'),('modal','modal triples'),('coref','coref triples')):
            m=re.search(r':%s\s*\((.*?)\)\s*(?=:temporal|:modal|:coref|\Z)'%sec,d,re.S)
        # count triples "(a :rel b)" per section
        for blk in re.findall(r'\(s\d+s0 / sentence(.*?)(?=\(s\d+s0 / sentence|\Z)',d,re.S):
            for sec,k in (('temporal','temporal triples'),('modal','modal triples'),('coref','coref triples')):
                m=re.search(r':%s\s*\((.*?)\)\)'%sec,blk,re.S)
                if m: c[k]+=len(re.findall(r'\(\s*\S+\s+:\S+\s+\S+?\s*\)',m.group(0)))
    return c
out={'gold':count(sorted(glob.glob('materials/full/data/gold/zh-*.umr')))}
for m,e in E.items():
    for tag,c in (('notes','n-diff-n527-r3-git'),('control','r0-spec-pb-search')):
        runs=sorted(glob.glob('%s/runs/%s/*/'%(e,c)))
        tot=count([f for r in runs for f in glob.glob(r+'zh-*.umr')])
        out['%s %s'%(m,tag)]={k:round(v/len(runs),1) for k,v in tot.items()}
json.dump(out,open('/tmp/claude-0/s/305093872796/scratchpad/markers.json','w'),ensure_ascii=False,indent=1)
keys=list(out['gold'])
print('%-22s %6s'%('marker','gold')+''.join(' %11s'%m for m in E))
for k in keys:
    print('%-22s %6s'%(k,out['gold'][k])+''.join(' %5s/%-5s'%(out[m+' control'][k],out[m+' notes'][k]) for m in E))
