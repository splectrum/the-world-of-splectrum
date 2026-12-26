# From the repo root: python3 plan/housekeeping/tools/link_authors.py <page.md> ...
# After refs.py: links entry authors to their person page (or Wikipedia) as other pages do, and drops a year
# letter (1927a) that sets nothing apart on this page. Reports entries still marked [U].
import re,sys,glob,collections
seen=collections.defaultdict(collections.Counter)
for f in glob.glob('docs/positioning/**/*.md',recursive=True):
    for n,u in re.findall(r'\*\*\[([^\]]+)\]\((/positioning/persons/[^)]+|https://en\.wikipedia\.org/[^)]+\)?)\)\*\*',open(f).read()): seen[n][u]+=1
for p in sys.argv[1:]:
    own='/'+p.replace('docs/','').removesuffix('.md')+'/'
    L=open(p).read().split('\n'); E=[i for i,l in enumerate(L) if l.startswith('- <span id="')]
    yrs=collections.Counter()
    for i in E:
        m=re.search(r'\*\*(?:\[)?([^\]*]+).*?\((\d{4})[a-z]?\)',L[i])
        if m: yrs[m.groups()]+=1
    n=0
    for i in E:
        l=L[i]; m=re.match(r'(- <span id="[^"]+"></span>)\*\*([^\[\]*]+)\*\*',l)
        if m and m.group(2) in seen:
            us=seen[m.group(2)]; u=max(us,key=lambda x:(x.startswith('/'),us[x]))
            if u!=own: l=l.replace('**%s**'%m.group(2),'**[%s](%s)**'%(m.group(2),u),1); n+=1
        m=re.search(r'\*\*(?:\[)?([^\]*]+).*?\((\d{4})([a-z])\)',l)
        if m and yrs[m.groups()[:2]]==1: l=l.replace('(%s%s)'%m.groups()[1:],'(%s)'%m.group(2),1)
        if '[U]' in l: print('  [U]',l[:90])
        L[i]=l
    open(p,'w').write('\n'.join(L)); print(p.split('/')[-1],'linked',n)
