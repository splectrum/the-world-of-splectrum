import sys,re
B=sys.argv[1]; keys=sys.argv[2:]
out=[]
def sents(t):
    t=re.sub(r'\n+','\n',t); L=[]
    for l in t.split('\n'): L+=re.split(r'(?<=[.?!"])\s+(?=[A-Z*\["])',l)
    return L
for k in keys:
    n=k.split('/')[1]; a=set(sents(open(f'{B}/frozen/{n}.md').read())); new=open(f'docs/positioning/persons/{k}.md').read()
    out.append(f'\n# {k}\n'+'\n'.join('- '+s for s in sents(new) if s.strip() and s not in a))
print('\n'.join(out))
