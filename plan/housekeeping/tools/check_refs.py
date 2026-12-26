# From the repo root: python3 plan/housekeeping/tools/check_refs.py [page.md ...] (default: every changed page under docs/)
# Reports ids cited without an entry, entries never cited, doubled ids, internal links without a page, descriptions
# outside 120-160 characters and working marks ([U], [C]) left in the text.
import subprocess,re,os,sys,glob
fs=sys.argv[1:] or [l[3:] for l in subprocess.run(['git','status','--short','-uall','docs'],capture_output=True,text=True).stdout.split('\n') if l.endswith('.md') and os.path.exists(l[3:])]
urls=set()
for f in glob.glob('docs/**/*.md',recursive=True):
    m=re.search(r'^permalink:\s*(\S+)',open(f).read(),re.M)
    u=m.group(1) if m else '/'+f[5:-3]+'/'
    urls.add(re.sub(r'/index$','',u.rstrip('/')))
    d=re.match(r'docs/_posts/(\d{4})-(\d\d)-\d\d-(.+)\.md',f)
    if d: urls.add('/blog/%s/%s/%s'%d.groups())
for f in fs:
    t=open(f).read(); ids=re.findall(r'<span id="([^"]+)"',t); used=set(re.findall(r'\]\(#([^)]+)\)',t))
    d=re.search(r'^description: "?(.*?)"?$',t,re.M); r=[]
    if used-set(ids): r.append(('no entry',sorted(used-set(ids))))
    if set(ids)-used: r.append(('not cited',sorted(set(ids)-used)))
    if len(ids)!=len(set(ids)): r.append(('doubled',[i for i in set(ids) if ids.count(i)>1]))
    bad=sorted({l for l in re.findall(r'\]\((/[^)#]*)',t) if l.rstrip('/') not in urls and l!='/' and not os.path.exists('docs'+l)})
    if bad: r.append(('no page',bad))
    if d and not 120<=len(d.group(1))<=160: r.append(('description',len(d.group(1))))
    if re.search(r'\[[UCSP]\]|\bU\)\*',t): r.append(('working mark','yes'))
    if r: print(f,r)
print(len(fs),'pages checked')
