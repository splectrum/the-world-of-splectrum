# From the repo root: python3 plan/housekeeping/tools/refs.py <page.md> [source.md ...]
# Rebuilds the page's References from the ids its body cites: the page's own entry first, else the first source's.
import re,sys,unicodedata
p=sys.argv[1]; t=open(p).read()
body,rest=t.split('## References\n',1)
tail=rest[rest.index('\n---'):] if '\n---' in rest else ''
pool={}
for f in [p]+sys.argv[2:]:
    for l in open(f).read().split('\n'):
        m=re.match(r'- <span id="([^"]+)"></span>',l)
        if m: pool.setdefault(m.group(1),l)
used=sorted(set(re.findall(r'\]\(#([^)]+)\)',body)))
def key(i):
    l=re.sub(r'\]\([^)]*\)',']',pool[i].split('</span>')[1]); l=l.lstrip('*[')
    return (unicodedata.normalize('NFKD',l.lower()).encode('ascii','ignore').decode(),i)
missing=[i for i in used if i not in pool]
open(p,'w').write(body+'## References\n\n'+'\n'.join(pool[i] for i in sorted([u for u in used if u in pool],key=key))+'\n'+tail)
print(p.split('/')[-1],'refs',len(used),'missing',missing,'words',len(body.split()))
