# Thursday 2026-12-24: the big sweeps

Jules, 2026-12-21: extra usage until the free reset on Friday morning, so Thursday runs as many tasks as possible. Pilots on Tuesday morning (2026-12-22), after the language work in progress; their briefs and batch lists are written here before Thursday, so Thursday is pure execution. No scheduled jobs: Jules opens the session. Every batch gets its own cold review; commits on Jules's word.

**Where it stands (2026-12-23):** everything ahead of Thursday is done and committed; the References sweep (section 2) and the 53 strong-candidate person pages (section 7) were brought forward and finished on 2026-12-22, committed and pushed; the References sweep is deployed, the person pages are not. On 2026-12-23 the flags the N1–N8 ripples had queued (wrong or unsourced statements on other pages, backing gaps on person pages) were fixed in three clusters on Opus, each cold-reviewed on Opus (commits f59c614, a5a4983, 94a850a), pushed, not deployed; what stays open sits in `plan/person-housekeeping/queue.md` (the N1–N8 sections and "From the queue cleanup"). The link check (section 4) started on 2026-12-23. Next: the full-site review (section 5), staged; the remaining person candidates come after it.
- Pilots done: References (Saussure on Fable, Democritus on Opus; rules in `process/page-structure.md`, Detailed rules), new person page (Davidson, with its ripple), deep research (Language).
- Run ahead: deep research on all eight meta subjects (section 8), the subjects restructure (section 1), the subjects audit and missing-subjects report (filed, `plan/improvement-reports/`).
- Briefs ready: References (section 2), new person pages (section 7, priority order), link check (section 4, cloud), full-site review (section 5, cloud, with Part 0 project context and Part 3 plan review).
- Deploy (Jules): References and the subjects restructure are both done and committed; today's undeployed changes go with them (Davidson, the two pilot pages, the glossary *Metalanguage* entry, *Language types → Formal*, the subjects restructure). Friday after the site review is the suggested moment.
- **Thursday starts with:** the full-site review (section 5), Run 1 (Parts 0, 1 and 3), then Part 2 in phases; the link check (section 4) was started on 2026-12-23.

## Order on the day (Jules, 2026-12-22)

**Unattended** (runs without Jules, in sequence; each batch cold-reviewed). Commits (Jules, 2026-12-22, for Thursday's unattended run): each batch is committed and pushed once its cold review is clean and the fixes are applied, one commit per batch; nothing is deployed until Jules says. The full-site review at the end doubles as the sanity check of the day's commits.
1. **References sweep** (section 2): done 2026-12-22.
2. **New person pages** (section 7): the 53 strong candidates done 2026-12-22; the remaining candidates after the link check and review.
3. **Link check** (section 4), after the References and person batches, so it covers their links.
4. **Full-site cold review** (section 5), last, on the new state: staged, Run 1 (Parts 0, 1, 3) first, then Part 2 in phases, one section per run.

**Collaborative** (with Jules):
6. **Subjects restructure** (section 1): done 2026-12-22.
7. **AI research and subject build** (the next step of *Why a cathedral*; `plan/ai/ai-meta-subject.md`).
8. **Remaining housekeeping** (section 3), optional.

Local: everything runs in this session with background agents; rendering checked on the local server. Batches that touch the same files run one after the other, never side by side.

## Models per task (Jules, 2026-12-21: more Fable, Opus as the fallback)

Fable 5.2 for the judgement-heavy work, falling back to Opus 5.5 if Fable is unavailable, runs out, or a batch comes back weaker. The pilots on 2026-12-22 run one page each on Fable and on Opus, so the choice rests on what they produce on this site's rules.

| Task | Model | Why |
|---|---|---|
| Subjects restructure: summaries in front matter, page openings | Fable 5.2 (fallback Opus) | each summary is a neutral one-line reading of a whole subject; register matters |
| Housekeeping (unnecessary detail, one home per story, See also, one phrasing) | Fable 5.2 (fallback Opus) | cutting and moving text without losing backing |
| References sweep (persons, subjects) | Opus 5.5 | prose rewiring by a clear rule, many pages; Fable if the pilot shows Opus missing names |
| Cold review of every batch | Fable 5.2 (fallback Opus) | a fresh reader at least as strong as the writer |
| Link check (cloud) | Sonnet 5.5 | mostly mechanical, with a judgement whether a link lands on the right person or work |
| Full-site cold review (cloud) | Fable 5.2 | the widest judgement of the day |
| New person pages (strong candidates) | Fable 5.2 (fallback Opus) | a reading of a whole person in the site's person template; research note first, cold check, cold review |
| AI research rounds (optional) | Fable 5.2 (fallback Opus) | sources, exact quotation, the map of a new field |

## 1. Subjects page restructure: done 2026-12-22

Run ahead of Thursday (Jules, 2026-12-22): all 58 subjects carry `index_name`, `field`, `summary` (meta subjects `meta_subject: true`); the summary shows under each H1 (`{% include subject-summary.html %}`), openings trimmed; `docs/positioning/subjects/index.md` is generated (meta subjects as one labelled line of links with one sentence below, then the A–Z folded by letter). Rules in `process/page-structure.md`. Cold-reviewed, fixes applied.

## 2. References sweep: done 2026-12-22

Brought forward and run on Tuesday afternoon (Jules, 2026-12-22: "there is plenty of budget at the moment"). Every positioning page carries References or cites no work: 12 person batches (letters a–z, about 320 pages) and 11 subject batches (the subjects, the metaphilosophy traditions, the seed ring, close affinity and the wider landscape), each converted on Opus, cold-reviewed on Fable, fixed, committed and pushed per batch; a cleanup commit after. Rules learned on the way are in `process/page-structure.md`, Detailed rules (Key works annotations checked term by term; placing sentences; medieval and early-modern works; a quotation is never link text). Flags for sources still to check are in `plan/person-housekeeping/queue.md` (person rounds and the subject section). Settled with Jules the same evening: lending copies, US-only public-domain scans and marxists.org translations may be linked (`process/working-rules.md`, Lawful copies only). Open: a list of blocked sources to open in a browser.

## 3. Housekeeping

From `plan/person-housekeeping/background-plan.md` (Track A sweeps from `submissions/site-review-2026-11-23.md`; Track B person rounds from `plan/person-housekeeping/queue.md`): unnecessary detail (first targets), same story on many pages (one home each), weak See also entries, persons nothing links to; site consistency, one phrasing (`plan/language/phrasing-glossary.md`). Batches: to write.

## 4. Link check across the site

Runs Thursday night in the cloud (Sonnet 5.5), after the day's batches are committed and pushed, so it covers their new links. Read-only on the site; one report.

Brief (paste into the cloud session):
- **Repo:** `splectrum/the-world-of-splectrum`, branch `main`, at the day's last commit. Pages are Markdown under `docs/`; the live site is https://splectrum.world. Do not edit, commit or push anything except the report file on a branch (or return it as text if pushing is not possible).
- **Scope:** every external link in `docs/**/*.md` except `docs/_site/` and the blog posts' tweet blocks: Wikipedia, DOIs, open copies (archive.org, Wikisource, Gutenberg, university and publisher pages), the Stanford and Internet Encyclopedias. Internal links (`/positioning/...`) checked against the built site's paths or the source files.
- **Checks per link:** status (follow redirects); for DOIs, a Crossref lookup (`api.crossref.org/works/<doi>`) — a DOI registered with the right title counts as good even when the publisher returns 403 or 202 (`process/page-structure.md`, Detailed rules); for Wikipedia, the API summary (with pauses: it rate-limits after about ten quick calls) to confirm the article is the person or work the text means, not a namesake or disambiguation page (known traps: see `plan/person-housekeeping/candidates.md` and the research notes' name-trap lists); for open copies, that the title and edition match the entry; for internal links, that the target exists.
- **Publisher links** that block automated checks (Science, PNAS, Royal Society, Wiley, OUP, MIT Press, eLife and others) are settled here by Crossref, not by Jules in a browser (Jules, 2026-12-22).
- **Lawful copies only** (`process/working-rules.md`): flag any link to a shadow library or a user upload of a copyrighted work.
- **Report:** `submissions/link-check-2026-12-24.md`: a table per page of broken, redirected, wrong-target and unlawful links, each with the line, the link and a proposed fix (the replacement URL checked, or "remove link, keep text"); a short summary at the top with counts. Fixes are applied locally the next day.

## 5. Full-site cold review

Runs in the cloud (Fable 5.2), after the link check is started (both read-only, no conflict) and after the day's batches are pushed, the queue cleanup of 2026-12-23 included. It is also the sanity check of the unattended commits (Jules, 2026-12-22).

**Staged** (Jules, 2026-12-23): a full read of every page in one session would cost many times the rest of the day's work, since the site is about 946,000 words (persons 520k, subjects 277k, the rest about 150k). So the cheap parts run first in one session, and Part 2 comes at the end in phases, one section per run, as far as the budget stretches. Every run writes to the same report; after Run 1, each run reads the report's Part 0 summary instead of redoing Part 0. The report can be read after any run.

**Run 1: Parts 0, 1 and 3.**
- **Repo:** as for the link check; read-only; one report file.
- **Model of the review:** the review of 2026-11-23 (`submissions/site-review-2026-11-23.md`): persons, subjects, SPLectrum's own surfaces, outward-facing pages, posts, repo rules; findings sorted into consistency work, breadth and the like. The rules to review against: `CLAUDE.md` and the files it indexes, above all `tone-of-voice/` and `process/` (`tone-of-voice/positioning-section.md` incl. "where the thinking is, not the arguing"; `process/page-structure.md` incl. References and its Detailed rules; `process/working-rules.md`); the reviewer agent's tests in `.claude/agents/reviewer.md`.
- **Part 0, the project first** (Jules, 2026-12-22): before reviewing, read where SPLectrum is and where it wants to go, so findings are judged against the project's direction, not only against rules. Where it is: `docs/index.md` (home), `docs/about.md`, `docs/seed/` (the principles), `docs/reality/` (the own voice: five pillars, core values), `docs/language/`, `docs/real-life/`, `docs/haicc.md`, `docs/p2p.md`, `docs/engineering/` (vision, principles, HAICC, Mycelium). Where it wants to be: `scheduled-tasks.md` (the open strands), `plan/why-a-cathedral/plan.md` (the current thread), the meta subjects' plan files (`plan/*/`), the improvement reports in `plan/improvement-reports/` (eight meta-subject reports, the subjects audit, the missing-subjects report), `plan/person-housekeeping/candidates.md`. A short summary of both opens the report.
- **Part 1, the sweep commits:** `git log` from 2026-12-22 (the References and person-page batches were brought forward to that day; the queue cleanup clusters of 2026-12-23 follow them); for each batch commit, sample its pages (at least one in five) and check the References rule was applied as briefed (section 2), no claims added beyond the page, anchors match, the new person pages (section 7) follow the template and agree with the pages that name them, the ripple links point to the right pages. List any commit that should be reverted or fixed, with the reason.
- **Part 3, the planned work itself:** overlaps (the same item owned by two plans, e.g. social cognition in the cognition and missing-subjects reports; attachment in the belonging plan), conflicts (a plan step against a rule or a later decision), stale items (plan entries the site has overtaken), and ordering (dependencies between plans, e.g. AI and cognition sharing connectionism; the being-and-becoming doorway taking tense from time). Read-only; Jules decides what changes.

**Part 2, the whole site, in phases at the end.** Each phase is one run over one section, in this order (highest stakes and smallest first; the persons last, since they were just swept twice with cold reviews and Part 1 samples them already); Jules says after each phase whether the next one runs:

| Phase | Section | Size |
|---|---|---|
| 2a | SPLectrum's own surfaces: home, about, `seed/`, `reality/`, `language/`, `real-life/`, `vocabulary/`, `tools/`, `engineering/`, `haicc.md`, `p2p.md` | ~120 pages, ~57k words |
| 2b | Posts (`_posts/`) | 90 posts, ~64k words |
| 2c | Positioning rings: `positioning/seed/`, `close-affinity/`, `wider-landscape/` | ~32 pages, ~27k words |
| 2d | Subjects (`positioning/subjects/`), split by meta subject if one run cannot hold it | 276 pages, ~277k words |
| 2e | Persons (`positioning/persons/`), by letter groups | 380 pages, ~520k words |

For each section: the state after the sweeps; what is wrong now (register slips, page-voice verdicts, SPLectrum vocabulary on neutral pages, upward links, broken structure, stale statements, duplicate stories without a home, index entries missing or out of order). Each finding is marked **already planned** (with a pointer to the plan or report that holds it) or **new**; the new ones lead.

**Report:** `submissions/site-review-2026-12-24.md`. Run 1 writes Part 0's summary first, then Part 1 (per commit: fine / fix / revert), then Part 3 (the plans), and leaves a Part 2 heading with one subsection per phase, filled as the phases run (new findings first, then already planned, grouped as the 2026-11-23 review was). Each finding gives the page, the line and a proposed fix. Each run updates the summary at the top with the three to five things that matter most so far, and says which phases are done. Nothing is applied by the review; Jules decides.

## 6. Optional: AI research rounds

The next step of *Why a cathedral* (`plan/why-a-cathedral/plan.md`, `plan/ai/ai-meta-subject.md`): research for the landing on AI in general, generative AI, how networks learn; `submissions/prediction-and-channels.md` alongside.

## 7. New person pages: the 53 strong candidates done 2026-12-22

Brought forward and run on Tuesday (Jules, 2026-12-22). All 53 strong candidates have pages (Davidson as the pilot, then batches N1–N8, commits bb2caec, 3affa77, 6189606, 2952cb4, 213374e, 10a0911, 4c52619, 5764dc6), each from a research note with its cold check (`submissions/<slug>-research.md`), cold-reviewed and fixed, in the persons index, with their ripple; committed and pushed, not deployed. Slug clashes settled as `wallace-d`, `clark-a`, `price-h`, `anderson-b`, `rosen-r`, `mccarthy-j`. Flags, blocked sources and prose fixes beyond the ripple sit in `plan/person-housekeeping/queue.md` (sections "New persons, batch N1" to "N8"). Rulings of the day are in `process/working-rules.md` (Lawful copies only: author copies, library scans, lending-copy search text, page numbers only where read).

Still to come (Jules, 2026-12-22: the remaining persons are done later, after the link check and site review): the candidates from the other coverage and scoping checks (the groups headed "From the <subject> … check" in `plan/person-housekeeping/candidates.md`), in the priority order Jules set: those named by two or more reports first (Evan Thompson, Jablonka, Hadot, Herbert Simon), then the rest, as the reports' improvement plans need them. The brief below stands for them.

**Brief** (pilot: Davidson, 2026-12-22; `submissions/davidson-research.md` with its cold check, `docs/positioning/persons/d/davidson.md`):
1. **Research note** (researcher, Fable): `submissions/<slug>-research.md`. First: grep `docs/` for the name *and* the person's main ideas, and `submissions/` and `plan/` for earlier research; list every page that names the person, what it attributes and how it links now (the ripple table). Sources: the encyclopedias (SEP, IEP) re-fetched for exact wording and for whose words a line is (encyclopedia author or thinker); primary texts only from lawful copies (`process/working-rules.md`); otherwise quotations as the encyclopedia quotes them, marked. Conflicts of dates and pages: the year the field cites, pages from Crossref or a lawful scan, the conflict recorded. Wikipedia identity checked through the API with pauses (it rate-limits after about ten quick calls); slug clashes checked against `docs/positioning/persons/` titles (see the candidates list). Ends with a page outline in the person template, entries ready to paste (checked against existing entries on the site: one work, one entry text), the ripple list, a persons-index entry, open checks.
2. **Cold check** (researcher): appended to the note; it wins over the body.
3. **Page** (Fable; Opus as fallback): the person template (`process/page-structure.md`), born with References (Detailed rules: own works bold and unlinked; copy existing entry texts; grep `docs/positioning` for an anchor before using it — a clash on another page is fine, anchors are page-local, but the entry text for the same work must match); compact: **900–1,400 words body**, cut in this order if over: examples, secondary pressers, career detail; critics inside each paragraph; a kept dispute never ends on the thinker's reply alone, and a critic comes with the reply where the source gives it; no page-voice verdicts, no SPLectrum vocabulary, no upward links; the opening sentence links the name to the encyclopedia entry (which is also a References entry); quotations attached to the claim their source made (complete a quoted sentence's other half where it turns); name fewer critics and attribute through the encyclopedia where an entry would cost a check without carrying an idea. Persons index: the summary entry and the letter's roster line, in alphabetical place.
4. **Cold review** (reviewer, Fable): against the note as corrected, the re-opened encyclopedias, the pages that name the person, the References rules; fixes applied.
5. **Ripple:** each page that names the person links to the new page (in-text names stay routed to entries; entry author links switch from Wikipedia to the person page; first unlinked mentions linked; a person moved from "External" to the Persons line where a subject keeps such lines); errors found on those pages fixed when a lawful source backs the fix, otherwise queued (`plan/person-housekeeping/queue.md`).
6. **Mechanical checks, scripted:** anchors match (none unused), entries sorted, description ≤155, body word count, page and index return 200 (allow about 40 seconds for the index to rebuild).
7. **Commit** per person or per small batch once the review is clean and fixes applied (authorised for Thursday); remove the name from `plan/person-housekeeping/candidates.md`.

Batches: one research agent per person (several in parallel), then pages; ripple edits to shared pages (How words mean, the hub, landings) one person at a time, never side by side.

## 8. Deep research on the meta subjects: done 2026-12-22

Run ahead of Thursday (Jules, 2026-12-22). All eight reports in `plan/improvement-reports/` (language, cognition, life, evolution, emergence, metaphilosophy coverage; AI and time scoping), notes in `plan/improvement-reports/deep-research/`; each report's improvement plan in its meta subject's plan file (to be done; filed for review), its candidates in `plan/person-housekeeping/candidates.md` and on the new-persons list (section 7).
