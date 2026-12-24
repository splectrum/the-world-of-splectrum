# usage: from rep import R ; R(batchdir, name, [(old,new),...])
def R(d,n,L):
    p=f'{d}/drafts/{n}.txt'; s=open(p).read()
    for a,b in L:
        if s.count(a)!=1: print('!!',n,s.count(a),a[:70]); continue
        s=s.replace(a,b)
    open(p,'w').write(s)
