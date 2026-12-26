# From the repo root: python3 plan/housekeeping/tools/letters.py k/kant ...
# Letters works of the same author and year (1784a, 1784b) in the references and where they are cited.
import re,sys
P='docs/positioning/persons/'
for p in sys.argv[1:]:
    f=P+p+'.md'; t=open(f).read(); g={}
    for i,a,y in re.findall(r'(?m)^- <span id="([^"]+)"></span>\*\*(.*?)\*\*[^(\n]*?(?:\([^)0-9\n]*\)[^(\n]*?)*\((\d{4})[a-z]?\)',t):
        g.setdefault((re.sub(r'\[|\]|\(.*?\)','',a),y),[]).append(i)
    for (a,y),ids in g.items():
        if len(ids)<2: continue
        ids.sort(); used=[re.search(r'\d{4}([a-z])$',i) for i in ids]; free=[c for c in 'abcdef' if c not in [u.group(1) for u in used if u]]
        for i,u in zip(ids,used):
            c=u.group(1) if u else free.pop(0)
            t=re.sub(r'(?m)^(- <span id="%s"></span>.*?\()%s[a-z]?(\))'%(re.escape(i),y),lambda m:m.group(1)+y+c+m.group(2),t,count=1)
            t=re.sub(r'\[%s\]\(#%s\)'%(y,re.escape(i)),'[%s%s](#%s)'%(y,c,i),t)
            print(p,i,y+c)
    open(f,'w').write(t)
