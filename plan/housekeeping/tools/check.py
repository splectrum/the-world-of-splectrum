# From the repo root: python3 plan/housekeeping/tools/check.py k/kant ...
# Prints words in the summary, characters in the description, references missing, unused, and sentences that stand twice.
import re,sys
for k in sys.argv[1:]:
    t=open('docs/positioning/persons/'+k+'.md').read()
    s=re.search(r"^summary: ['\"]?(.*?)['\"]?$",t,re.M).group(1); d=re.search(r'^description: "?(.*?)"?$',t,re.M).group(1)
    ids=set(re.findall(r'<span id="([^"]+)"',t)); used=set(re.findall(r'\]\(#([^)]+)\)',t))
    b=t.split('## References')[0]; ss=re.split(r'(?<=[.!?])\s+',b)
    print(k,len(s.split()),len(d),'missing',used-ids,'unused',ids-used,'dup',[x[:50] for x in set(ss) if ss.count(x)>1 and len(x)>12])
