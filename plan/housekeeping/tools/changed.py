# From the repo root: python3 plan/housekeeping/tools/changed.py work/sNN
# For the second check: writes changed-<group>.txt with every sentence that differs from the frozen draft (or from HEAD,
# for a linking page that was not frozen). Groups: the pages named in groups.txt in the folder ("name: word word ..."), rest in "other".
import subprocess,os,re,sys
W='plan/housekeeping/'+sys.argv[1]
G=[(l.split(':')[0],l.split(':')[1].split()) for l in open(W+'/groups.txt') if ':' in l]
fs=[l[3:] for l in subprocess.run(['git','status','--short','-uall','docs'],capture_output=True,text=True).stdout.split('\n') if l and os.path.exists(l[3:])]
S=lambda t:[s for l in t.split('\n') if l for s in re.split(r'(?<=[.!?”"]) (?=[A-Z*\[“"])',l)]
out={}
for f in fs:
    z=W+'/frozen/'+f.replace('docs/positioning/','').replace('/','-')
    old=open(z).read() if os.path.exists(z) else subprocess.run(['git','show','HEAD:'+f],capture_output=True,text=True).stdout
    o=set(S(old)); n=[s for s in S(open(f).read()) if s not in o]
    if n: out.setdefault(next((g for g,w in G if any(x in f for x in w)),'other'),[]).append('## '+f+'\n'+'\n'.join('- '+s for s in n))
for g,v in out.items(): open(W+'/changed-%s.txt'%g,'w').write('\n\n'.join(v)+'\n'); print(g,len(v),'pages',sum(len(x.split()) for x in v),'words')
