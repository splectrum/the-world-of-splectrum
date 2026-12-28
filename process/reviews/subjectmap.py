#!/usr/bin/env python3
"""Facts per subject, for the review of the collection of subjects (process/reviews/collection-of-subjects.md).

Usage: python3 -I process/reviews/subjectmap.py <out-dir>   (run from the repo root)

Writes <out-dir>/subjectmap.md:
  1. every subject listed in the A-Z: pages, words, where it is linked from (SPLectrum's own pages by group,
     meta subjects, other subjects, persons)
  2. every page inside a subject: words and the same link counts, links from its own subject left out
Links show use, not value: the review decides on content. Drafted posts (dated 2030) are left out.
"""
import os, re, sys, collections

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
S = 'docs/positioning/subjects/'

def url(p):
    p = p[len('docs'):-3]
    return (p[:-len('index')] if p.endswith('/index') else p + '/')

def front(t, k):
    m = re.search(r'^' + k + r': *"?(.*?)"? *$', t.split('\n---', 1)[0], re.M)
    return m.group(1) if m else ''

pages = {}
for d, _, fs in os.walk('docs'):
    if '/_site' in d or '/assets' in d:
        continue
    for f in fs:
        p = os.path.join(d, f)
        if f.endswith('.md') and not (p.startswith('docs/_posts/') and f[:4] >= '2030'):
            pages[p] = open(p, encoding='utf8').read()

GROUPS = [('docs/_posts/', 'posts'), ('docs/seed/', 'seed'), ('docs/reality/', 'reality'), ('docs/real-life/', 'real life'),
          ('docs/engineering/', 'engineering'), ('docs/language/', 'language'), ('docs/vocabulary/', 'vocabulary'),
          ('docs/tools/', 'tools'), ('docs/positioning/persons/', 'persons'), (S, 'subjects'), ('docs/positioning/', 'rings')]
SKIP = ('docs/positioning/persons/index.md', S + 'index.md', 'docs/blog/')
group = lambda p: next((g for pre, g in GROUPS if p.startswith(pre)), 'top')

subjects = {p: front(t, 'index_name') for p, t in pages.items() if p.startswith(S) and front(t, 'index_name')}
meta = {p for p in subjects if front(pages[p], 'meta_subject') == 'true'}

def home(p):
    """The listed subject a subject page belongs to: the nearest one above it."""
    if p in subjects:
        return p
    d = os.path.dirname(p)
    while len(d) > len(S):
        if d + '/index.md' in subjects:
            return d + '/index.md'
        d = os.path.dirname(d)

links = collections.defaultdict(set)
for p, t in pages.items():
    if p.startswith(SKIP):
        continue
    for u in re.findall(r'(?:\]\(|href=["\'])(/[^)\s#"\']*)', t):
        links[u if u.endswith('/') else u + '/'].add(p)

def row(targets, own):
    src = {s for t in targets for s in links[url(t)]} - own
    n = collections.Counter(group(s) for s in src)
    site = ', '.join(f'{g} {n[g]}' for g in ('seed', 'reality', 'rings', 'language', 'vocabulary', 'tools', 'engineering', 'real life', 'posts', 'top') if n[g])
    subs = {home(s) for s in src if group(s) == 'subjects'} - {None}
    return (site or 'none', ', '.join(sorted(subjects[s] for s in subs & meta)) or '-',
            ', '.join(sorted(subjects[s] for s in subs - meta)) or '-', n['persons'])

words = lambda p: len(re.sub(r'^---\n.*?\n---\n', '', pages[p], count=1, flags=re.S).split('\n## References')[0].split())
bundle = collections.defaultdict(set)
for p in pages:
    if p.startswith(S) and p != S + 'index.md' and home(p):
        bundle[home(p)].add(p)

with open(os.path.join(out, 'subjectmap.md'), 'w', encoding='utf8') as f:
    f.write('# Listed subjects\n\n| Subject | Field | Pages | Words | SPLectrum\'s own pages | Meta subjects | Other subjects | Persons |\n|---|---|---|---|---|---|---|---|\n')
    for p in sorted(subjects, key=lambda x: subjects[x].lower()):
        b = bundle[p]
        a = row(b, b)
        f.write(f"| {subjects[p]}{' (M)' if p in meta else ''} `{p[len(S):]}` | {front(pages[p], 'field')} | {len(b)} | {sum(map(words, b))} | {a[0]} | {a[1]} | {a[2]} | {a[3]} |\n")
    f.write('\n# Pages inside a subject\n\nLinks from the page\'s own subject are left out.\n\n| Page | Title | Words | SPLectrum\'s own pages | Meta subjects | Other subjects | Persons |\n|---|---|---|---|---|---|---|\n')
    for h in sorted(subjects, key=lambda x: subjects[x].lower()):
        for p in sorted(bundle[h] - {h}):
            a = row({p}, bundle[h])
            f.write(f"| `{p[len(S):]}` | {front(pages[p], 'title')} | {words(p)} | {a[0]} | {a[1]} | {a[2]} | {a[3]} |\n")
print(len(subjects), 'subjects,', sum(len(b) - 1 for b in bundle.values()), 'pages inside them')
orphans = [p for p in pages if p.startswith(S) and p != S + 'index.md' and not home(p)]
if orphans:
    print('no listed subject above:', *orphans, sep='\n  ')
