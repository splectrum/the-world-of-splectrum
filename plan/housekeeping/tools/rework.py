# Write a reworked person page: python3 plan/housekeeping/tools/rework.py k/kant <draft file>
# Draft: header lines, then a line ====, then the body (biography, ---, the sections; no H1, no references).
#   DESC: description (max 156 characters)   SUM: description line, who this is and what they are known for (max 50 words)   SEE: See also line (optional; none removes it)
#   REF: a full reference line, <span id="x-1999"></span>**Name** (1999)...
#   FROM: <path under docs/positioning> <reference id>   copies a reference from another page; from a person's own page the name is linked, and links to the page being made are taken out
# Keeps title and order, drops references that are not used, sorts the rest, reports broken links.
# Running it again overwrites edits made by hand on the page.
import re,sys,os
import datetime
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))+'/'
P=ROOT+'docs/positioning/persons/'
def run(k,bf):
    f=P+k+'.md'; f=f if os.path.exists(f) else P+k+'/index.md'
    t=open(f).read(); h,body=open(bf).read().split('\n====\n'); D={'REF':[]}
    for l in h.split('\n'):
        if not l.strip(): continue
        a,b=l.split(':',1); b=b.strip()
        if a=='REF': D['REF'].append(b)
        elif a=='FROM':
            ff,i=b.split(); s=open(P+'../'+ff).read(); m=re.search(r'(?m)^- (<span id="%s">.*)$'%re.escape(i),s); assert m,(k,'no ref',b)
            x=re.sub(r'\*\*\[([^\]]+)\]\(/positioning/persons/'+re.escape(k)+r'/\)\*\*',r'**\1**',m.group(1))
            x=re.sub(r'(?<!\*)\[([^\]]+)\]\(/positioning/persons/'+re.escape(k)+r'/\)(?!\*)',r'\1',x)  # own name elsewhere in the line
            o=re.match(r'persons/(\w/[\w-]+)(/index)?\.md$',ff)
            if o and o.group(1)!=k:  # first author, unlinked on the author's own page
                w=re.search(r'(?m)^title: "?([^"(\n]+)',s).group(1).split()[-1].lower()
                x=re.sub(r'^(<span id="[^"]*"></span>)\*\*([^\[\]*]+)\*\*',lambda y:y.group(1)+('**[%s](/positioning/persons/%s/)**'%(y.group(2),o.group(1)) if y.group(2).split(',')[0].split()[-1].lower()==w else '**'+y.group(2)+'**'),x)
            D['REF'].append(x)
        else: D[a]=b
    n=len(D['SUM'].split()); assert n<=50,(k,'summary',n); assert len(D['DESC'])<=156,(k,'desc',len(D['DESC']))
    t=re.sub(r"(?m)^summary: .*$",lambda m:"summary: '"+D['SUM'].replace("'","''")+"'",t,count=1)
    t=re.sub(r'(?m)^description: .*$',lambda m:'description: "'+D['DESC'].replace('"','\\"')+'"',t,count=1)
    t=re.sub(r'(?m)^lastmod: .*$','lastmod: '+datetime.date.today().isoformat(),t,count=1)
    i=t.index('\n',t.index('\n# '))+0; i=t.index('\n',t.index('\n# ')+1); j=t.index('## References') if '## References' in t else len(t)
    refs=t[j:]; m=re.search(r'\n---\n\s*\nSee also:.*',refs,re.S); see=m.group(0) if m else ''
    core=refs[:m.start()] if m else refs
    R=re.findall(r'(?m)^- <span id="([^"]+)"></span>.*$',core); L={re.search(r'id="([^"]+)"',x).group(1):x for x in re.findall(r'(?m)^- <span id=.*$',core)}
    import subprocess
    old=subprocess.run(['git','-C',P,'show','HEAD:./'+os.path.relpath(f,P)],capture_output=True,text=True).stdout
    for x in re.findall(r'(?m)^- <span id=.*$',old): L.setdefault(re.search(r'id="([^"]+)"',x).group(1),x)
    for x in D['REF']:
        x=x if x.startswith('- ') else '- '+x; L[re.search(r'id="([^"]+)"',x).group(1)]=x
    use=set(re.findall(r'\]\(#([^)]+)\)',body)); heads=set()
    miss=use-set(L); drop=set(L)-use; assert not miss,(k,'missing',miss)
    if 'SEE' in D: see='' if D['SEE']=='none' else '\n---\n\nSee also: '+D['SEE']+'\n'
    def key(x): return (re.sub(r'[\[\]*]','',re.search(r'\*\*(.*?)\*\*',x).group(1)).split(',')[0].lower(), re.search(r'id="[^"]*?(\d{4}\w?)?"',x).group(1) or '9999', x)
    items=sorted((L[u] for u in use),key=key)
    t=t[:i]+'\n\n{% include person-summary.html %}\n\n'+body.strip()+'\n\n---\n\n## References\n\n'+'\n'.join(items)+'\n'+(see if see else '')
    if not t.endswith('\n'): t+='\n'
    open(f,'w').write(t)
    links=set(re.findall(r'\]\((/[^)#]+)',body+see)); 
    bad=[l for l in links if not any(os.path.exists(ROOT+'docs'+l.rstrip('/')+s) for s in('.md','/index.md'))]
    print(k,'| words',len(body.split()),'| summary',n,'| desc',len(D['DESC']),'| dropped refs',sorted(drop),'| bad links',bad)
if __name__=='__main__': run(sys.argv[1],sys.argv[2])
