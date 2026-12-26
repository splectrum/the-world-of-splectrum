# From the repo root: python3 plan/housekeeping/tools/inbound_subjects.py <output folder> a/assembly-theory/extensions ...
# Writes for each subject page every paragraph on the site that links to it.
import re,glob,os,sys
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
D={f:open(f).read() for f in glob.glob('docs/**/*.md',recursive=True)}
for k in sys.argv[2:]:
    p='docs/positioning/subjects/'+k+'.md'
    if p not in D: p='docs/positioning/subjects/'+k+'/index.md'; assert p in D,k
    u='/positioning/subjects/'+re.sub(r'/index$','',k)
    res=[]
    for f,t in sorted(D.items()):
        if f==p: continue
        ps=[x for x in t.split('\n') if re.search(re.escape(u)+r'(/?\)|/?#|/?")',x)]
        if ps: res.append('## '+f+'\n'+'\n'.join('- '+x for x in ps))
    n=re.sub(r'/index$','',k).replace('/','-')
    open(os.path.join(out,n+'.md'),'w').write(f'# {p}: {len(res)} linking pages\n\n'+'\n\n'.join(res)+'\n')
    print(k,len(res))
