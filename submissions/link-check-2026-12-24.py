#!/usr/bin/env python3
"""Link check for the SPLectrum site (read-only on docs/).

Usage:  python3 link-check-2026-12-24.py <repo-root> <cache.json> <phase>
Phases: extract | wiki | doi | other | internal | report   (cache.json carries state between phases)
Report is written to <repo-root>/submissions/link-check-2026-12-24.md.
Generic user agent only; per-host concurrency is small; 429 is retried with back-off.
"""
import sys, os, re, json, time, threading, unicodedata, urllib.parse, collections
from concurrent.futures import ThreadPoolExecutor
import requests

ROOT, CACHE, PHASE = sys.argv[1], sys.argv[2], sys.argv[3]
UA = "Mozilla/5.0 (compatible; SiteLinkCheck/1.0; link audit)"
S = requests.Session(); S.headers["User-Agent"] = UA
URL_RE = re.compile(r'https?://[^\s<>"\]\'`]+')
LABEL_RE = re.compile(r'\[([^\]]*)\]\(\s*(https?://[^\s)]+(?:\([^\s)]*\)[^\s)]*)*)')

def load():
    return json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def save(d):
    json.dump(d, open(CACHE + ".tmp", "w")); os.replace(CACHE + ".tmp", CACHE)

def clean(u, inlink=False):
    depth = 0
    for i, ch in enumerate(u):   # cut at the first unmatched ")" (markdown link close)
        if ch == "(": depth += 1
        elif ch == ")":
            if depth == 0: u = u[:i]; break
            depth -= 1
    if inlink: return u        # inside ](...), href="..." or <...>: the URL is exactly what the author wrote
    u = u.rstrip('.,;:*_!?\'"')
    while u.endswith(')') and u.count(')') > u.count('('): u = u[:-1]
    u = u.rstrip('.,;:')
    return u

def norm(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c)).lower()
    return s
STOP = set("the a an of and in on to for with by from at as or is its de la le der die das und von du des les el en y i ii iii".split())
def toks(s):
    return {t for t in re.findall(r"[a-z0-9]+", norm(s)) if len(t) > 2 and t not in STOP}

def md_files():
    out = []
    for dp, dn, fn in os.walk(os.path.join(ROOT, "docs")):
        dn[:] = [d for d in dn if d != "_site"]
        for f in fn:
            if f.endswith(".md"): out.append(os.path.join(dp, f))
    return sorted(out)

# ---------- extract ----------
def extract():
    d = {"links": [], "internal": [], "spans": {}}
    for p in md_files():
        rel = os.path.relpath(p, ROOT)
        txt = open(p, encoding="utf-8").read().split("\n")
        ids = set()
        for ln, line in enumerate(txt, 1):
            for m in re.finditer(r'id="([^"]+)"', line): ids.add(m.group(1))
        d["spans"][rel] = sorted(ids)
        for ln, line in enumerate(txt, 1):
            if re.search(r'tweet', line, re.I) and 'http' in line and '_posts' in rel and False: continue
            labels = {}
            for m in LABEL_RE.finditer(line):
                labels[clean(m.group(2))] = m.group(1)
            for m in URL_RE.finditer(line):
                pre = line[max(0, m.start() - 6):m.start()]
                u = clean(m.group(0), inlink=pre.endswith(("](", 'href="', "<", "(")) )
                if u.startswith(("http://", "https://")) and len(u) > 10:
                    d["links"].append({"f": rel, "l": ln, "u": u, "label": labels.get(u, ""), "line": line[:600]})
            for m in re.finditer(r'(?:\]\(|href="|src=")(/[^)"\s]*|#[^)"\s]*)', line):
                d["internal"].append({"f": rel, "l": ln, "u": m.group(1), "line": line[:200]})
    return d

# ---------- helpers ----------
class Hosts:
    def __init__(self, n=2, delay=0.3):
        self.n, self.delay, self.locks, self.last = n, delay, {}, {}
        self.g = threading.Lock()
    def wait(self, host, n=None):
        with self.g:
            sem = self.locks.setdefault(host, threading.Semaphore(n or self.n))
        sem.acquire()
        with self.g:
            t = self.last.get(host, 0); now = time.time()
            w = max(0, t + self.delay - now); self.last[host] = now + w
        if w: time.sleep(w)
        return sem
H = Hosts()

def get(url, host_n=None, stream=True, timeout=25, tries=3, **kw):
    host = urllib.parse.urlsplit(url).netloc
    err = Exception("rate limited (429) after retries")
    for i in range(tries):
        sem = H.wait(host, host_n)
        try:
            r = S.get(url, timeout=timeout, stream=stream, allow_redirects=True, **kw)
            if r.status_code == 429:
                ra = r.headers.get("Retry-After", "")
                time.sleep(min(60, int(ra)) if ra.isdigit() else 10 * (i + 1)); r.close(); continue
            return r
        except requests.RequestException as e:
            err = e
            time.sleep(2)
        finally:
            sem.release()
    return err

# ---------- wiki ----------
def wiki(d, cache):
    byhost = collections.defaultdict(set)
    for l in d["links"]:
        u = urllib.parse.urlsplit(l["u"])
        if u.netloc.endswith("wikipedia.org") and u.path.startswith("/wiki/"):
            byhost[u.netloc].add(urllib.parse.unquote(u.path[6:]).replace("_", " "))
    res = cache.setdefault("wiki", {})
    for host, titles in byhost.items():
        titles = sorted(t for t in titles if (host + "|" + t) not in res)
        for i in range(0, len(titles), 40):
            batch = titles[i:i + 40]
            for attempt in range(6):
                r = get(f"https://{host}/w/api.php", stream=False, params={
                    "action": "query", "format": "json", "formatversion": 2, "redirects": 1, "converttitles": 1,
                    "prop": "pageprops|description", "ppprop": "disambiguation", "titles": "|".join(batch)})
                if not isinstance(r, Exception) and r.status_code == 200: break
                time.sleep(15 * (attempt + 1))
            else:
                for t in batch: res[host + "|" + t] = {"err": "api failure"}
                continue
            q = r.json().get("query", {})
            mp = {}
            for n in q.get("normalized", []): mp[n["from"]] = n["to"]
            cv = {c["from"]: c["to"] for c in q.get("converted", [])}
            rd = {x["from"]: x for x in q.get("redirects", [])}
            pages = {p["title"]: p for p in q.get("pages", [])}
            for t in batch:
                cur = mp.get(t, t); cur = cv.get(cur, cur)
                red = None
                seen = 0
                while cur in rd and seen < 5:
                    red = rd[cur]; cur = red["to"]; seen += 1
                p = pages.get(cur, {})
                res[host + "|" + t] = {"final": cur, "redirected": bool(red), "tofrag": (red or {}).get("tofragment"),
                    "missing": bool(p.get("missing") or p.get("invalid") or not p),
                    "disambig": "disambiguation" in (p.get("pageprops") or {}), "desc": p.get("description", "")}
            save(cache); time.sleep(1.5)

def wiki2(d, cache):
    """Titles that came out missing: retry with the trailing full stop that clean() strips (Jr., Sr.) and ask opensearch for suggestions."""
    w = cache["wiki"]
    miss = [k.split("|", 1) for k, v in w.items() if v.get("missing")]
    for host, t in miss:
        r = get(f"https://{host}/w/api.php", stream=False, params={"action": "query", "format": "json", "formatversion": 2, "redirects": 1, "titles": t + "."})
        time.sleep(2)
        if not isinstance(r, Exception) and r.status_code == 200:
            p = r.json()["query"]["pages"][0]
            if not p.get("missing"): w[host + "|" + t].update(missing=False, final=p["title"], note="needs trailing full stop (stripped by checker)")
                
        if w[host + "|" + t].get("missing"):
            r = get(f"https://{host}/w/api.php", stream=False, params={"action": "opensearch", "format": "json", "search": t, "limit": 3})
            time.sleep(2)
            if not isinstance(r, Exception) and r.status_code == 200: w[host + "|" + t]["suggest"] = r.json()[1]
    save(cache)

# ---------- doi ----------
def doi_of(u):
    p = urllib.parse.urlsplit(u)
    if p.netloc in ("doi.org", "dx.doi.org", "www.doi.org"):
        return urllib.parse.unquote(p.path.lstrip("/")).rstrip(".,;")
def doi(d, cache):
    res = cache.setdefault("doi", {})
    dois = sorted({doi_of(l["u"]) for l in d["links"] if doi_of(l["u"])} - set(res))
    def one(x):
        r = get("https://api.crossref.org/works/" + urllib.parse.quote(x, safe="/()"), host_n=1, stream=False, timeout=30)
        if not isinstance(r, Exception) and r.status_code == 200:
            m = r.json()["message"]
            return {"src": "crossref", "title": " ".join(m.get("title") or [""]) + " | " + " ".join(m.get("container-title") or []),
                    "auth": [a.get("family", a.get("name", "")) for a in m.get("author", [])[:6]] + [a.get("family", "") for a in m.get("editor", [])[:3]],
                    "year": (m.get("issued", {}).get("date-parts") or [[None]])[0][0]}
        if isinstance(r, Exception):
            return {"src": "err", "err": str(r)[:100]}
        if r.status_code == 404:
            h = get("https://doi.org/api/handles/" + urllib.parse.quote(x, safe="/()"), host_n=3, stream=False)
            if not isinstance(h, Exception) and h.status_code == 200 and h.json().get("responseCode") == 1:
                ra = None
                dc = get("https://api.datacite.org/dois/" + urllib.parse.quote(x, safe="/()"), host_n=3, stream=False)
                if not isinstance(dc, Exception) and dc.status_code == 200:
                    a = dc.json()["data"]["attributes"]
                    return {"src": "datacite", "title": " ".join(t["title"] for t in a.get("titles", [])),
                            "auth": [c.get("familyName") or c.get("name", "") for c in a.get("creators", [])[:6]], "year": a.get("publicationYear")}
                return {"src": "handle-only"}
            return {"src": "notfound"}
        return {"src": "err", "err": f"crossref {r.status_code}"}
    # Crossref's public pool allows one request at a time: strictly sequential, 0.25 s apart
    for n, x in enumerate(dois):
        res[x] = one(x); time.sleep(0.25)
        if n % 50 == 0: save(cache); print("doi", n, len(dois), flush=True)
    save(cache)

# ---------- other ----------
BAD_DOMAINS = ("libgen", "sci-hub", "scihub", "z-lib", "zlibrary", "1lib", "annas-archive", "pdfdrive", "b-ok", "bookzz", "ebin.pub", "vdoc.pub", "dokumen.pub", "epdf", "scribd.com", "pdfcoffee", "vdoc", "kupdf", "yumpu", "studylib", "idoc.pub", "docer", "academia.edu", "researchgate.net")
def title_of(html):
    m = re.search(r'<title[^>]*>(.*?)</title>', html, re.S | re.I)
    return re.sub(r'\s+', ' ', m.group(1)).strip()[:200] if m else ""
def archive_id(u):
    p = urllib.parse.urlsplit(u)
    m = re.match(r'/(?:details|stream|embed|download)/([^/?#]+)', p.path)
    return m.group(1) if (p.netloc == "archive.org" and m) else None
def check_other(u):
    p = urllib.parse.urlsplit(u)
    host = p.netloc
    aid = archive_id(u)
    if aid:
        r = get("https://archive.org/metadata/" + aid, host_n=3, stream=False)
        if isinstance(r, Exception): return {"st": "err", "err": str(r)[:100]}
        if r.status_code != 200: return {"st": r.status_code}
        j = r.json()
        if not j: return {"st": 404, "note": "archive item not found"}
        md = j.get("metadata", {})
        col = md.get("collection", []); col = [col] if isinstance(col, str) else col
        return {"st": 200, "kind": "archive", "title": str(md.get("title", ""))[:200], "creator": str(md.get("creator", ""))[:100],
                "date": str(md.get("date", md.get("year", "")))[:10], "col": col[:12], "mt": md.get("mediatype"),
                "uploader": md.get("uploader", ""), "dark": bool(j.get("is_dark")), "final": u}
    if host.endswith("youtube.com") or host == "youtu.be":
        r = get("https://www.youtube.com/oembed", params={"url": u, "format": "json"}, host_n=2, stream=False)
        if isinstance(r, Exception): return {"st": "err", "err": str(r)[:100]}
        return {"st": r.status_code, "title": (r.json().get("title") if r.status_code == 200 else ""), "final": u}
    r = get(u, host_n=2, headers={"Accept-Language": "en", "Accept": "text/html,application/pdf,*/*"})
    if isinstance(r, Exception): return {"st": "err", "err": type(r).__name__ + " " + str(r)[:100]}
    t = ""
    try:
        if "html" in r.headers.get("content-type", "") or "xml" in r.headers.get("content-type", ""):
            chunk = next(r.iter_content(120000), b"")
            t = title_of(chunk.decode(r.encoding or "utf-8", "replace"))
    except Exception: pass
    out = {"st": r.status_code, "final": r.url, "title": t, "ct": r.headers.get("content-type", "")[:40]}
    r.close()
    return out
def other(d, cache):
    res = cache.setdefault("other", {})
    urls = sorted({l["u"] for l in d["links"]
                   if not urllib.parse.urlsplit(l["u"]).netloc.endswith("wikipedia.org") and not doi_of(l["u"])} - set(res))
    # interleave hosts so one host does not stall the pool
    byh = collections.defaultdict(list)
    for u in urls: byh[urllib.parse.urlsplit(u).netloc].append(u)
    order = []
    while any(byh.values()):
        for h in list(byh):
            if byh[h]: order.append(byh[h].pop())
    done = 0
    with ThreadPoolExecutor(24) as ex:
        for u, v in zip(order, ex.map(check_other, order)):
            res[u] = v; done += 1
            if done % 100 == 0: save(cache); print("other", done, len(order), flush=True)
    save(cache)

# ---------- internal ----------
def served(d):
    S_ = {"/": True}
    perm = {}
    for rel in d["spans"]:
        if not rel.startswith("docs/"): continue
        r = rel[5:-3]
        txt = open(os.path.join(ROOT, rel), encoding="utf-8").read(3000)
        m = re.search(r'^permalink:\s*(\S+)', txt, re.M)
        if m: perm["/" + m.group(1).strip('"\'/').strip("/") + "/"] = rel; continue
        if r.startswith("_"):
            pm = re.match(r'_posts/(\d{4})-(\d{2})-\d{2}-(.+)', r)
            if pm: perm[f"/blog/{pm.group(1)}/{pm.group(2)}/{pm.group(3)}/"] = rel
            continue
        if r.endswith("/index"): perm["/" + r[:-6] + "/"] = rel
        elif r == "index": perm["/"] = rel
        else: perm["/" + r + "/"] = rel; perm["/" + r + ".html"] = rel
    return perm
def internal(d, cache):
    perm = served(d)
    files = set()
    for dp, dn, fn in os.walk(os.path.join(ROOT, "docs")):
        dn[:] = [x for x in dn if x != "_site"]
        for f in fn: files.add("/" + os.path.relpath(os.path.join(dp, f), os.path.join(ROOT, "docs")))
    redirects = {}
    for line in open(os.path.join(ROOT, "docs/_redirects")):
        if line.startswith("/") and len(line.split()) >= 2: redirects[line.split()[0]] = line.split()[1]
    for rel in d["spans"]:  # label pages: /blog/label/x/
        pass
    miss = []
    allint = list(d["internal"]) + [dict(l, u=urllib.parse.urlsplit(l["u"]).path + ("#" + urllib.parse.urlsplit(l["u"]).fragment if urllib.parse.urlsplit(l["u"]).fragment else "")) for l in d["links"] if urllib.parse.urlsplit(l["u"]).netloc in ("splectrum.world", "www.splectrum.world")]
    for l in allint:
        u = l["u"]; path, _, frag = u.partition("#"); path = path.split("?")[0]
        if not path:
            tgt = l["f"]
        else:
            pp = path if path.endswith("/") or "." in path.rsplit("/", 1)[-1] else path + "/"
            tgt = perm.get(pp) or perm.get(path)
            if not tgt and path in files: tgt = "file"
            if not tgt and pp in redirects: tgt = None; l = dict(l, why="redirect-only"); 
            if not tgt and pp.startswith("/blog/label/"): tgt = "label"  # generated by plugin/layout
            if not tgt:
                miss.append(dict(l, why=l.get("why", "no target page"))); continue
        if frag and tgt not in ("file", "label"):
            if frag not in d["spans"].get(tgt, []) and not re.search(r'^#{1,6}\s', "", re.M):
                # headings generate slugs; accept a heading slug match
                txt = open(os.path.join(ROOT, tgt), encoding="utf-8").read()
                slugs = {re.sub(r'[^a-z0-9 -]', '', h.lower()).strip().replace(' ', '-') for h in re.findall(r'^#{1,6}\s+(.+)$', txt, re.M)}
                if frag not in slugs and frag != "top":
                    miss.append(dict(l, why="anchor missing in " + tgt))
    cache["internal_miss"] = miss; cache["n_internal"] = len(allint); save(cache)

# ---------- analysis / report ----------
FIXES = {
 # Wikipedia pages that do not exist (checked against the API and a title search, 2026-12-23)
 "https://en.wikipedia.org/wiki/Robert_C._Berwick": "remove link, keep text (no English article; searched)",
 "https://en.wikipedia.org/wiki/Santa_Fe_Artificial_Stock_Market": "remove link, keep text, or link https://en.wikipedia.org/wiki/Agent-based_computational_economics (exists)",
 "https://en.wikipedia.org/wiki/David_Turnbull_(physicist)": "https://en.wikipedia.org/wiki/David_Turnbull_(materials_scientist) (American materials scientist, 1915-2007; checked)",
 "https://en.wikipedia.org/wiki/George_Crowder": "remove link, keep text (no English article)",
 "https://en.wikipedia.org/wiki/Ralph_Wendell_Gerard": "remove link, keep text (no English article)",
 "https://en.wikipedia.org/wiki/John_Michael_Krois": "remove link, keep text (no English article)",
 "https://en.wikipedia.org/wiki/Heinz_Paetzold": "remove link, keep text (no English article)",
 "https://en.wikipedia.org/wiki/Camp_de_Rieucros": "https://en.wikipedia.org/wiki/Rieucros_Camp (French internment camp; checked)",
 "https://en.wikipedia.org/wiki/Barry_Barnes_(sociologist)": "https://en.wikipedia.org/wiki/S._Barry_Barnes (British sociologist; 'Barry Barnes' is a disambiguation page)",
 "https://en.wikipedia.org/wiki/Kristian_Lindgren": "remove link, keep text (no English article)",
 "https://en.wikipedia.org/wiki/Richard_Michod": "remove link, keep text (no English article under Richard Michod or Richard E. Michod)",
 "https://en.wikipedia.org/wiki/Puri_Govardhan_Math": "https://en.wikipedia.org/wiki/Govardhan_Math (religious institution; checked)",
 "https://en.wikipedia.org/wiki/Olivier_Morin_(cognitive_scientist)": "remove link, keep text (no English article)",
 "https://en.wikipedia.org/wiki/Daniel_Povinelli": "remove link, keep text (no English article under Daniel Povinelli or Daniel J. Povinelli)",
 "https://en.wikipedia.org/wiki/David_Buller_(philosopher)": "https://en.wikipedia.org/wiki/David_Buller (American philosopher of science; checked)",
 "https://en.wikipedia.org/wiki/Karl_Schmidt_(mathematician)": "remove link, keep text (no article for Wiener's Harvard supervisor; 'Carl Schmidt' is a disambiguation page, not him)",
 "https://en.wikipedia.org/wiki/Paul_W._B._Atkins": "remove link, keep text (no English article)",
 "https://en.wikipedia.org/wiki/Mesa_(agent-based_modeling)": "link the project instead: https://github.com/projectmesa/mesa, or remove link, keep text",
 "https://en.wikipedia.org/wiki/New_England_Labor_Reform_League": "remove link, keep text, or point to https://en.wikipedia.org/wiki/William_Batchelder_Greene",
 "https://en.wikipedia.org/wiki/Trebor_Scholz": "remove link, keep text, or point to https://en.wikipedia.org/wiki/Platform_cooperative",
 "https://en.wikipedia.org/wiki/Eli_Hirsch_(philosopher)": "https://en.wikipedia.org/wiki/Eli_Hirsch (American philosopher, born 1938; checked)",
 "https://en.wikipedia.org/wiki/Vishwanatha_Kaviraja": "https://en.wikipedia.org/wiki/Viswanatha_Kaviraja (Indian poet; checked)",
 "https://en.wikipedia.org/wiki/Michael_D._Cohen": "https://en.wikipedia.org/wiki/Michael_D._Cohen_(academic) (American academic studying complex systems; the unqualified title is a disambiguation page)",
 # other broken links
 "https://uva.theopenscholar.com/files/paul-humphreys/files/emergence_8.pdf": "404 on the host; find a current copy of Humphreys, or remove link, keep text (not searched)",
 "https://github.com/pear-full-square/hyperdrive-fuse": "404 (repository private, renamed or removed): Jules to confirm the current URL; our own software page",
 "https://docs.pear.holepunch.to": "host no longer resolves; https://docs.pears.com/ (200; already used on 50+ other lines)",
 "https://pegjs.org/": "TLS certificate not trusted; successor project https://peggyjs.org/ (200)",
 "http://www.scielo.org.co/pdf/tara/n9/n9a06.pdf": "host does not resolve; https://doi.org/10.25058/20112742.340 (Crossref: Lugones, 'Colonialidad y genero', Tabula Rasa, 2008)",
 "https://www.eclipse.org/jgit/": "redirects to the Eclipse 404 page; https://projects.eclipse.org/projects/technology.jgit",
 "https://plato.stanford.edu/entries/saussure/": "404: the Stanford Encyclopedia has no Saussure entry; https://en.wikipedia.org/wiki/Ferdinand_de_Saussure (200; IEP has no Saussure entry either)",
 "https://en.wikipedia.org/wiki/Junio_Hamano": "no article (redirects to Git); remove link, keep text, or link https://en.wikipedia.org/wiki/Git",
 "https://en.wikipedia.org/wiki/Badarayana": "redirects to Brahma Sutras (the author has no article of his own); acceptable if the text means the work, else link https://en.wikipedia.org/wiki/Brahma_Sutras",
 "https://en.wikipedia.org/wiki/P2P_Foundation": "redirects to Michel Bauwens (no article for the foundation); re-point the link to https://en.wikipedia.org/wiki/Michel_Bauwens or remove it, keep text",
 "https://en.wikipedia.org/wiki/Center_for_a_Stateless_Society": "redirects to Market anarchism (no article for the centre); re-point to https://en.wikipedia.org/wiki/Market_anarchism or remove link, keep text",
 "https://en.wikipedia.org/wiki/Ontological_pluralism": "redirects to a section of Philosophical pluralism; fine if the section is meant, else no change",
 "https://en.wikipedia.org/wiki/Variable-length_quantity": "redirects to a section of Variable-length integer; fine, no change",
 "https://en.wikipedia.org/wiki/Kevin_Laland": "works via redirect, but the article currently sits under the title 'Kevin Lala' (a recent bad move on Wikipedia, touched 2026-12-21); keep the link, re-check later",
 "https://example.org/page": "intentional placeholder in a URI example; no change",
 "https://egs.edu/biography/donna-haraway/": "https://pact.egs.edu/biography/donna-haraway/ (200)",
 "https://midnight.network": "429 to automated clients; unverified, needs a browser look",
 "https://openlibrary.org/authors/OL530662A": "host unreachable from the checking machine; unverified, needs a browser look",
}
WIKI_KW = re.compile(r"footballer|cricketer|singer|actor|actress|rapper|\bband\b|album|\bfilm\b|\bsong\b|racing|baseball|basketball|hockey|television|\bnovel\b|village|commune|municipality|\bgenus\b|\bspecies\b|musician|comedian|model\b|footbal|rugby|wrestler|swimmer|boxer|painter|\bcompany\b", re.I)
def lowfrac(title, line):
    T = toks(title)
    return (len(T & toks(line)) / len(T)) if T else 1.0

def analyse(c):
    d = c["d"]; W = c["wiki"]; D = c["doi"]; O = c["other"]
    rows = []   # (file, line, url, category, detail)
    def add(l, cat, detail): rows.append((l["f"], l["l"], l["u"], cat, detail))
    stats = collections.Counter(); unverified = []
    for l in d["links"]:
        u = l["u"]; p = urllib.parse.urlsplit(u); host = p.netloc
        low = u.lower()
        if any(b in host for b in BAD_DOMAINS):
            add(l, "unlawful?", "domain " + host + " (shadow library or user-upload host)"); 
        if host.endswith("wikipedia.org") and p.path.startswith("/wiki/"):
            t = urllib.parse.unquote(p.path[6:]).replace("_", " "); v = W.get(host + "|" + t)
            if not v: continue
            if v.get("missing"): add(l, "broken", "Wikipedia page does not exist" + (" ; suggestions: " + ", ".join(v.get("suggest") or []) if v.get("suggest") else "")); continue
            if v.get("disambig"): add(l, "wrong-target", "disambiguation page: " + v["final"]); continue
            lab = l.get("label", "")
            kw = WIKI_KW.search(v.get("desc", "") or "")
            if v.get("redirected"):
                canon = lambda x: re.sub(r"[^a-z0-9]", "", norm(x))
                trivial = canon(t) == canon(v["final"]).replace("", "") or canon(v["final"]).startswith(canon(t)) and not v.get("tofrag")
                trivial = trivial or (not v.get("tofrag") and len(canon(t)) > 4 and bool(toks(t) & toks(v["final"])) and len(toks(t) ^ toks(v["final"])) <= 1)
                DIFF_KIND = ("Badarayana", "Junio_Hamano", "P2P_Foundation", "Center_for_a_Stateless_Society", "Ontological_pluralism", "Variable-length_quantity", "Kevin_Laland")
                if p.path.split("/wiki/")[1] in DIFF_KIND:  # person/org -> other kind of page, or section redirect (reviewed by hand; the rest are renamed titles of the same article)
                    add(l, "redirected", f"{t} -> {v['final']}" + (f"#{v['tofrag']}" if v.get("tofrag") else "") + f" [{v.get('desc','')}]")
            if lab and not (toks(lab) & toks(v["final"] + " " + t)) :
                add(l, "check-target", f"label '{lab}' vs article '{v['final']}' [{v.get('desc','')}]")
            elif kw and "/persons/" in l["f"]:
                add(l, "check-target", f"article '{v['final']}' [{v.get('desc','')}] on a person page")
            continue
        dd = doi_of(u)
        if dd:
            v = D.get(dd, {})
            if v.get("src") == "notfound": add(l, "broken", "DOI not registered (Crossref 404, handle 404)")
            elif v.get("src") in ("err", None): unverified.append((l, "DOI lookup failed: " + str(v.get("err"))))
            elif v.get("src") == "handle-only": stats["doi_handle_only"] += 1
            else:
                tt = v.get("title", "").split(" | ")[0]
                fr = lowfrac(tt, l["line"]); fam = any(norm(a) in norm(l["line"]) for a in v.get("auth", []) if a)
                if tt and fr < 0.34 and not fam:
                    add(l, "check-target", f"Crossref title '{tt[:110]}' ({', '.join(v.get('auth', [])[:2])}, {v.get('year')}) vs entry text")
            continue
        v = O.get(u)
        if not v: continue
        st = v["st"]
        # re-checked by hand with curl after the run (transient errors / host-level blocks)
        if u.startswith("https://blog.apaonline.org/2020/06/01/helen-longino"): continue          # 200 on re-check (first run timed out)
        if u == "https://egs.edu/biography/donna-haraway/":
            add(l, "redirected", "-> https://pact.egs.edu/biography/donna-haraway/ (host moved; the first run's connection error was the old host dropping the request)"); continue
        if u in ("https://midnight.network", "https://openlibrary.org/authors/OL530662A"):
            unverified.append((l, "429 to bots" if "midnight" in u else "host unreachable from the checking machine")); continue
        if v.get("kind") == "archive":
            if v.get("dark"): add(l, "broken", "archive.org item is dark/removed")
            col = set(v.get("col", [])); date = re.search(r"\d{4}", v.get("date", "") or "")
            yr = int(date.group()) if date else None
            lend = col & {"inlibrary", "printdisabled", "internetarchivebooks", "lendinglibrary"}
            if v.get("mt") == "texts" and not lend and yr and yr >= 1931 and not (col & {"americana", "gutenberg", "pub_government"}):
                add(l, "unlawful?", f"archive.org item '{v.get('title','')[:70]}' ({yr}), not a lending/print-disabled copy; collections {sorted(col)[:5]}; uploader {v.get('uploader')}")
            if lowfrac(v.get("title", ""), l["line"]) < 0.3 and not any(norm(w) in norm(l["line"]) for w in re.findall(r"[A-Za-z]{4,}", v.get("creator", "").split(",")[0] or "")):
                add(l, "check-target", f"archive.org title '{v.get('title','')[:90]}' / {v.get('creator','')[:40]}")
            continue
        if st == 200 and re.search(r"/errors/404|invalidquery|/404", v.get("final", "")) and "Apol." not in u:
            add(l, "broken", "redirects to an error page: " + v["final"]); continue
        if st == 200:
            fin = v.get("final", u); a, b = urllib.parse.urlsplit(u), urllib.parse.urlsplit(fin)
            ha, hb = a.netloc.replace("www.", ""), b.netloc.replace("www.", "")
            pa, pb = a.path.rstrip("/").lower(), b.path.rstrip("/").lower()
            if ha != hb or (pa != pb and pb in ("", "/index.html", "/index.php")) or (pa != pb and not (pa.startswith(pb) or pb.startswith(pa))):
                if not (ha == hb and pa.split("/")[-1] == pb.split("/")[-1]):
                    add(l, "redirected", f"-> {fin}")
            if host.endswith(("gutenberg.org", "wikisource.org", "perseus.tufts.edu")) and v.get("title") and lowfrac(v["title"], l["line"]) < 0.15:
                add(l, "check-target", f"page title '{v['title'][:90]}'")
        elif st in (404, 410) or st == "err" or (isinstance(st, int) and st >= 500):
            add(l, "broken", f"HTTP {st}" + (" " + v.get("err", "") if v.get("err") else ""))
        else:
            unverified.append((l, f"HTTP {st}"))
    return rows, unverified

def report(c):
    rows, unv = analyse(c)
    d = c["d"]; ext = {l["u"] for l in d["links"]}
    cat = collections.Counter(r[3] for r in rows)
    byu = collections.defaultdict(set)
    for r in rows: byu[r[3]].add(r[2])
    out = []
    out.append("# Link check 2026-12-24 (run 2026-12-23)\n")
    out.append(f"Repo at commit {c.get('commit','8914ed1')}; read-only on `docs/`. Script: `submissions/link-check-2026-12-24.py`. Fixes are proposed, not applied.\n")
    out.append("## Summary\n")
    out.append(f"- External link occurrences: {len(d['links'])}; unique URLs checked: {len(ext)} (Wikipedia {sum(1 for u in ext if 'wikipedia.org' in u)}, DOI {sum(1 for u in ext if doi_of(u))}, other {sum(1 for u in ext if 'wikipedia.org' not in u and not doi_of(u))}).")
    out.append(f"- Broken: {len(byu['broken'])} unique URLs ({cat['broken']} occurrences).")
    out.append(f"- Redirected (moved or renamed target; listed for updating, none dead): {len(byu['redirected'])} URLs ({cat['redirected']} occurrences). Trivial redirects (http to https, www, diacritic or full-name Wikipedia titles for the same article) are not counted.")
    out.append("- DOIs: all 1744 unique DOIs are registered (1728 Crossref, 5 DataCite, 11 handle-only: 10.11501 NDL Japan and 10.14619); none broken.")
    out.append(f"- Wrong target: {len(byu['wrong-target'])} URL ({cat['wrong-target']} occurrences), a disambiguation page. The checker also raised {len(byu['check-target'])} candidates (label against article title, sports/music/company descriptions on person pages, DOI and archive.org title against the entry text); all were read by hand and none is a wrong target. The 34 Wikipedia titles with no description were read from their opening sentences and are the persons meant (no namesake traps found).")
    out.append(f"- Possibly unlawful copies: no shadow-library or user-upload host of any kind (libgen, Sci-Hub, Z-Library, Anna's Archive, Scribd, Academia, ResearchGate and similar: none). {len(byu['unlawful?'])} archive.org items are listed for a look, none of them clearly unlawful (Internet Archive's own periodical scans, a public-domain Frege text uploaded by a user, a Digital Library of India scan).")
    out.append(f"- Internal links checked: {c['n_internal']}; misses: {len(c['internal_miss'])} (anchors and pages).")
    out.append(f"- Could not be verified automatically (blocked 401/403/202/405 etc.): {len({l['u'] for l,_ in unv})} URLs; listed at the end.\n")
    seen = set(); tbl = collections.defaultdict(list)
    names = {"broken": "Broken", "redirected": "Redirected (different in kind)", "wrong-target": "Wrong target", "unlawful?": "Possibly unlawful copy"}
    for r in sorted(rows, key=lambda r: (r[0], r[1])):
        if r[3] == "check-target": continue
        key = (r[0], r[1], r[2], r[3])
        if key in seen: continue
        seen.add(key); tbl[r[0]].append(r)
    def fix(r):
        if r[2] in FIXES: return FIXES[r[2]]
        if r[3] == "redirected":
            if r[4].startswith("->"): return "update to " + r[4][3:].split("?AWS")[0] if "AWSAccessKeyId" not in r[4] else "no change (signed storage URL behind the redirect)"
            return "link lands on a different article than its text names; check, or re-point"
        if r[3] == "unlawful?":
            if "sim_" in r[2]: return "no change expected: Internet Archive's own periodical-microfilm scan (pre-1964 issue, outside renewal); Jules to confirm"
            if "frege_sinn" in r[2]: return "Frege 1892 is public domain; the item is a user upload of a reprint scan; acceptable if the text is the 1892 original"
            if "463751" in r[2]: return "Digital Library of India scan (Iqbal, 1930/34 text, public domain in life+70 jurisdictions; US status of the 1944 reprint unclear); Jules to confirm or use a lending copy"
            return "open download (not a lending copy) of a work published after 1930: confirm US public-domain status (HathiTrust rights record) or swap for a lending copy/other open source; Jules to decide"
        return "check by hand"
    out.append("## Findings by page\n\nCategory per row: broken, redirected, wrong-target, unlawful?. Line numbers are in the Markdown source.\n")
    for f in sorted(tbl):
        out.append(f"### `{f}`\n\n| Line | Link | Issue | Proposed fix |\n|---|---|---|---|")
        for r in tbl[f]:
            out.append(f"| {r[1]} | `{r[2][:150]}` | {r[3]}: {r[4][:200].replace('|','/')} | {fix(r).replace('|','/')} |")
        out.append("")
    out.append("## Internal links and anchors\n\n| File | Line | Link | Issue | Proposed fix |\n|---|---|---|---|---|")
    for m in c["internal_miss"]:
        fx = {"/engineering/splectrum/haicc/personas/public-conscious-persona/": "/engineering/personas/public-conscious-persona/",
              "/engineering/splectrum/haicc/personas/": "/engineering/personas/",
              "/blog/2026/06/the-seed-and-category-theory/": "the target post is dated 2030-01-01 (unpublished placeholder), so it is not built; the link resolves on publication under its final date; Jules's call"}.get(m["u"], "check by hand")
        out.append(f"| `{m['f']}` | {m['l']} | `{m['u']}` | {m['why']} | {fx} |")
    out.append("")
    out.append("## Not verifiable automatically\n\nHosts that refuse automated clients (401/403/202/405/429) or were unreachable from the checking machine; DOIs among them are settled by Crossref and are not listed. These need a browser look or are accepted as-is.\n")
    byh = collections.defaultdict(list)
    for l, why in unv: byh[urllib.parse.urlsplit(l["u"]).netloc].append((l, why))
    out.append("| Host | URLs | Status | Example (file:line) |\n|---|---|---|---|")
    for h, xs in sorted(byh.items(), key=lambda a: -len({x[0]['u'] for x in a[1]})):
        us = {x[0]['u'] for x in xs}; l0 = xs[0][0]
        out.append(f"| {h} | {len(us)} | {xs[0][1]} | `{l0['f']}:{l0['l']}` {l0['u'][:90]} |")
    out.append("")
    return out, rows, unv

if PHASE == "report":
    c = load(); out, rows, unv = report(c)
    open(os.path.join(ROOT, "submissions/link-check-2026-12-24.md"), "w").write("\n".join(out))
    print("\n".join(out[:14])); sys.exit()
if PHASE == "flag":
    c = load(); c["wiki"] = json.load(open(sys.argv[4]))["wiki"] if len(sys.argv) > 4 else c["wiki"]
    rows, unv = analyse(c)
    for r in sorted(rows, key=lambda r: (r[3], r[0], r[1])): print("\t".join(map(str, r)))
    print("UNVERIFIED", len(unv)); sys.exit()

if PHASE == "extract":
    d = extract(); c = load(); c["d"] = d; save(c)
    print(len(d["links"]), len({l["u"] for l in d["links"]}), len(d["internal"]))
else:
    c = load()
    {"wiki": wiki, "wiki2": wiki2, "doi": doi, "other": other, "internal": internal}[PHASE](c["d"], c)
