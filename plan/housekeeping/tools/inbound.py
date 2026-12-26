# From the repo root: python3 plan/housekeeping/tools/inbound.py <output folder> k/kant ...
# Writes for each person <letter>-<name>.md: every paragraph on the site that links to the page or names the person beside such a link.
import re,glob,os,sys
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
D={f:open(f).read() for f in glob.glob('docs/**/*.md',recursive=True) if not f.endswith('persons/index.md')}
for k in sys.argv[2:]:
    p='docs/positioning/persons/'+k+'.md'
    if p not in D: p='docs/positioning/persons/'+k+'/index.md'
    u='/positioning/persons/'+k
    ttl=re.search(r'title: "?([^"(\n]+)',D[p]).group(1).strip(); sur=ttl.split()[-1]
    res=[]
    for f,t in sorted(D.items()):
        if f==p or not re.search(re.escape(u)+r'(/|\)|#|")',t): continue
        ps=[x for x in t.split('\n') if (u+'/' in x or sur in x) and not x.startswith('- <span') and not x.startswith('[Home]')]
        if ps: res.append('## '+f+'\n'+'\n'.join('- '+re.sub(r'\]\((/|#|http)[^)]*\)',']',x) for x in ps))
    open(os.path.join(out,k.replace('/','-')+'.md'),'w').write(f'# {p} ({ttl}): {len(res)} linking pages\n\n'+'\n\n'.join(res)+'\n')
    print(k,len(res))
