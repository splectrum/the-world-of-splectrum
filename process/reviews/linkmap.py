#!/usr/bin/env python3
"""Link map of the persons and subjects layer, for the layer review (process/reviews/persons-and-subjects.md).

Usage: python3 -I process/reviews/linkmap.py <out-dir>   (run from the repo root)

Writes to <out-dir>:
  linkmap.json        one row per person/subject page: lastmod, words, inbound counts per source group
  tiers.md            persons and subject bundles by tier, readable
  crosslinks.md       per subject bundle: subjects and persons linked to, whether they link back, and unanswered inbound links
  slugs.md            person slug -> title, for same-surname checks
  refchecks.md        reference mechanism: links leaving the layer, broken layer links,
                      external (Wikipedia/SEP) links on a name that has a person page (half-states; check by hand)
Counts both markdown links and <a href> links. Name matching for half-states throws false positives
(same surnames, a page linking its own subject); treat it as a candidate list.
"""
import os, re, sys, json, collections

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
os.chdir('docs')

def url(p):
    p = p[:-3]
    if p.endswith('/index'):
        p = p[:-6]
    return '/' + p + '/'

pages = {}
for d, _, fs in os.walk('.'):
    if d.startswith('./_site') or d.startswith('./assets'):
        continue
    for f in fs:
        if f.endswith('.md'):
            p = os.path.join(d, f)[2:]
            pages[p] = open(p, encoding='utf8').read()

GROUPS = [('blog/', 'blog-labels'), ('seed/', 'seed'), ('reality/', 'reality'), ('real-life/', 'real-life'),
          ('positioning/seed/', 'ring'), ('positioning/close-affinity/', 'ring'), ('positioning/wider-landscape/', 'ring'),
          ('positioning/persons/index', 'person-index'), ('positioning/subjects/index', 'subject-index'),
          ('positioning/persons/', 'person'), ('positioning/subjects/', 'subject'), ('positioning/', 'pos-top'),
          ('language/', 'bottom'), ('vocabulary/', 'bottom'), ('tools/', 'bottom'), ('engineering/', 'engineering')]

def group(p):
    if p.startswith('_posts/'):
        return 'draft' if p[7:11] > '2029' else 'blog'
    for pre, g in GROUPS:
        if p.startswith(pre):
            return g
    return 'top'

SITE = ['blog', 'seed', 'reality', 'real-life']          # what counts as site need
OTHER = ['top', 'bottom', 'engineering', 'blog-labels', 'pos-top', 'draft']

layer = {url(p): p for p in pages if group(p) in ('person', 'subject')}
urls = {url(p) for p in pages}
linkre = re.compile(r'(?:\]\(|href=["\'])(/[^)\s#"\']*)')
inb = collections.defaultdict(lambda: collections.defaultdict(set))
body_from_subject = collections.defaultdict(set)
leaving, broken = [], []

for p, t in pages.items():
    g = group(p)
    body = re.split(r'^#+\s*See also.*$', t, flags=re.M | re.I)[0]
    for m in linkre.finditer(t):
        u = m.group(1)
        if not u.endswith('/') and '.' not in u.split('/')[-1]:
            u += '/'
        if u.startswith(('/positioning/persons/', '/positioning/subjects/')):
            if u in layer and u != url(p):
                inb[u][g].add(p)
                if g == 'subject' and m.start() < len(body):
                    body_from_subject[u].add(p)
            elif u not in urls and u not in ('/positioning/persons/', '/positioning/subjects/'):
                broken.append((p, u))
        if g in ('person', 'subject') and not (u.startswith(('/positioning/persons', '/positioning/subjects', '/assets')) or u in ('/', '/positioning/')):
            leaving.append((p, u))

rows = []
for u, p in sorted(layer.items()):
    c = {g: len(v) for g, v in inb[u].items()}
    lm = re.search(r'^lastmod:\s*(\S+)', pages[p], re.M)
    row = dict(url=u, path=p, kind=group(p), lastmod=lm.group(1) if lm else '', words=len(pages[p].split()),
               site=sum(c.get(g, 0) for g in SITE), ring=c.get('ring', 0), other=sum(c.get(g, 0) for g in OTHER),
               layer=c.get('person', 0) + c.get('subject', 0), subject_body=sorted(body_from_subject[u]),
               site_sources=sorted(set().union(*[inb[u][g] for g in SITE if g in inb[u]])))
    if row['kind'] == 'person':
        row['tier'] = ('1 site' if row['site'] else '2 via subject' if row['subject_body'] else
                       '3 ring-only' if row['ring'] else '3 other-only' if row['other'] else
                       '4 dangling (persons only)' if row['layer'] else '4 dangling (unlinked)')
    rows.append(row)
json.dump(rows, open(os.path.join(out, 'linkmap.json'), 'w'), indent=0)

with open(os.path.join(out, 'tiers.md'), 'w') as f:
    f.write('# Tiers\n\nPersons: 1 site = linked from blog/seed/reality/Real Life; 2 = linked in a subject page body '
            '(check it is meaningful); 3 = rings or other surfaces only; 4 = dangling.\n\n')
    P = [r for r in rows if r['kind'] == 'person']
    for t, n in sorted(collections.Counter(r['tier'] for r in P).items()):
        f.write(f'## Persons, {t}: {n}\n\n')
        if not t.startswith('1'):
            f.write(' '.join(r['url'].split('/')[-2] for r in P if r['tier'] == t) + '\n\n')
    bundles = collections.defaultdict(list)
    for r in rows:
        if r['kind'] == 'subject':
            bundles['/'.join(r['url'].split('/')[:5]) + '/'].append(r)
    bt = collections.defaultdict(list)
    for k, xs in bundles.items():
        t = ('1 site' if any(x['site'] for x in xs) else '3 ring-only' if any(x['ring'] for x in xs) else
             '3 other-only' if any(x['other'] for x in xs) else '4 dangling')
        bt[t].append(f"{k.split('/')[-2]} ({len(xs)}p, {sum(x['words'] for x in xs)}w)")
    for t in sorted(bt):
        f.write(f'## Subject bundles, {t}: {len(bt[t])}\n\n' + ', '.join(sorted(bt[t])) + '\n\n')

# Crosslinks: a subject bundle (hub and pieces, first folder under the letter) or a person is one node.
def node(u):
    return '/'.join(u.split('/')[:5]) + '/'

pairs = collections.defaultdict(set)
for u, row in ((r['url'], r) for r in rows):
    for g in ('person', 'subject'):
        for p in inb[u][g]:
            if node(url(p)) != node(u):
                pairs[node(url(p))].add(node(u))
short = lambda us: ', '.join(sorted(('p:' if '/persons/' in x else '') + x.split('/')[-2] for x in us)) or 'none'
with open(os.path.join(out, 'crosslinks.md'), 'w') as f:
    f.write('# Crosslinks per subject bundle\n\nPersons are marked p:. Candidates to read, not faults: a link needs no answer '
            'unless the other page speaks of the same idea.\n\n')
    for s in sorted({node(r['url']) for r in rows if r['kind'] == 'subject'}):
        to, fro = pairs[s], {a for a, bs in pairs.items() if s in bs}
        f.write(f"## {s.split('/')[-2]}\n\n- Both ways: {short(to & fro)}\n- Links to, no link back: {short(to - fro)}\n"
                f"- Linked from, not answered: {short(fro - to)}\n\n")

names = {}
for r in rows:
    if r['kind'] == 'person':
        m = re.search(r'^title:\s*"?([^"(\n]+)', pages[r['path']], re.M)
        if m:
            names[m.group(1).strip()] = r['url']
ext = re.compile(r'\[([^\]]+)\]\((https?://(?:en\.wikipedia\.org|plato\.stanford\.edu)[^)]*)\)')
half = [(p, m.group(1)) for p, t in pages.items() for m in ext.finditer(t)
        if m.group(1).strip() in names and names[m.group(1).strip()] != url(p)]
with open(os.path.join(out, 'refchecks.md'), 'w') as f:
    f.write(f'# Reference checks\n\n## Links leaving the layer: {len(leaving)}\n\n' + ''.join(f'- {a} -> {b}\n' for a, b in leaving))
    f.write(f'\n## Broken layer links: {len(broken)}\n\n' + ''.join(f'- {a} -> {b}\n' for a, b in broken))
    f.write(f'\n## External link on a name with a person page (candidates): {len(half)}\n\n' + ''.join(f'- {a}: {b}\n' for a, b in half))
with open(os.path.join(out, 'slugs.md'), 'w') as f:
    f.write('# Person slugs and titles (check same-surname slugs before asserting a page)\n\n')
    for r in rows:
        if r['kind'] == 'person':
            m = re.search(r'^title:\s*"?([^"\n]+)', pages[r['path']], re.M)
            f.write(f"- {r['url'].split('/')[-2]}: {m.group(1).strip() if m else '?'}\n")
print(f'{len(rows)} layer pages; outputs in {out}')
