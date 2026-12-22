# Thursday 2026-12-24: the big sweeps

Jules, 2026-12-21: extra usage until the free reset on Friday morning, so Thursday runs as many tasks as possible. Pilots on Tuesday morning (2026-12-22), after the language work in progress; their briefs and batch lists are written here before Thursday, so Thursday is pure execution. No scheduled jobs: Jules opens the session. Every batch gets its own cold review; commits on Jules's word.

**Where it stands (2026-12-22, after the language round was committed and deployed, ddfeb0c):** next is the pilots, not yet started:
Pilots needed for the unattended run: References and one new person page end to end; the Subjects pilot belongs with the collaborative part.

1. **References pilot (done 2026-12-22):** three person pages and one subject page converted to the References rule (`process/page-structure.md`; Key works dissolved into References, names tied to works routed through entries). One page run on Fable 5.2 and one on Opus 5.5, to settle the model for the sweep. Jules checks the result; then the brief and the batch list (about 12–15 batches, disjoint files) are written into section 2.
2. **Subjects pilot:** the index design (how `/positioning/subjects/` reads a summary from each subject's front matter; meta subjects first; the A–Z folded like the persons index) and three or four subjects with their summary in front matter, used as index entry and page opening. Jules checks; then brief and batches into section 1.
3. Then the briefs for housekeeping (section 3) and the person pages (section 7: research note per person, cold check, page, review, ripple) and the cloud briefs (sections 4 and 5).

## Order on the day (Jules, 2026-12-22)

**Unattended** (runs without Jules, in sequence; each batch cold-reviewed). Commits (Jules, 2026-12-22, for Thursday's unattended run): each batch is committed and pushed once its cold review is clean and the fixes are applied, one commit per batch; nothing is deployed until Jules says. The full-site review at the end doubles as the sanity check of the day's commits.
1. **Deep research on the meta subjects** (section 8), first (Jules, 2026-12-22): its improvement plans complete the new-persons list before the person pages are built. Read-only, so it runs beside step 2 from the start, one subject at a time.
2. **References sweep** (section 2), from the start, beside step 1.
3. **New person pages** (section 7): the full list, including the deep research's candidates, with their ripple after the References batches.
4. **Link check** (section 4), after the References and person batches, so it covers their links.
5. **Full-site cold review** (section 5), last, on the new state.

**Collaborative** (with Jules):
6. **Subjects restructure** (section 1).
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

## 1. Subjects page restructure

Task-list entry *Subjects page: meta subjects first, the A–Z folded*: meta subjects at the top of `/positioning/subjects/`; the A–Z folded like the persons index, meta subjects kept in it too; each subject gets a summary stored once in front matter, used as the index entry and as the page's opening. Pilot: three or four subjects and the index design (how the index reads the front matter). Brief and batches: to write after the pilot.

## 2. References sweep

Brief (pilots done 2026-12-22, Jules: "the two pages look good, go with your rule calls"):
- **Rule:** `process/page-structure.md`, *References at the bottom of the page*, including its *Detailed rules*. Positioning only.
- **Worked examples:** subject pages — the language meta subject (`docs/positioning/subjects/l/language/`, e.g. `language-and-thought.md`, `what-makes-a-language.md`); person pages — `docs/positioning/persons/s/saussure.md` (a modern author with translations) and `docs/positioning/persons/d/democritus.md` (an ancient author: collection, translation, testimonies).
- **Per page:** every name tied to a work goes through its entry; Key works dissolved into the body (persons); entries checked (Crossref for DOIs, open copies matching the edition, Wikipedia links to the right person); no new claims beyond what the page says, except a sentence placing a former key work; voice kept; lastmod updated; anchors match; page returns 200.
- **Model:** Opus 5.5 for the batches (the Democritus pilot on Opus was as good as the Saussure pilot on Fable); Fable for each batch's cold review.
- **Per batch:** one agent converts; one cold review (reviewer) checks a sample of every page and all anchors; fixes applied; one commit per batch (authorised for Thursday). Findings outside the brief go to `plan/person-housekeeping/queue.md`.
- **Lawful copies only** (`process/working-rules.md`): never shadow-library copies or user uploads of copyrighted works; where the original is not lawfully open, check against the quoting source and mark it.
- **Entry consistency across batches:** before writing an entry, grep `docs/positioning` for the anchor or title; reuse the existing entry text.

Batches (files disjoint; persons first, then subjects; Saussure and Democritus done):
- Persons: P1 a, c · P2 b · P3 d, e · P4 f, g · P5 h · P6 i, j, k, n, o, q · P7 l · P8 m · P9 p, r · P10 s · P11 t, v · P12 w, z (318 pages with Key works).
- Subjects (pages without References; the language meta subject is done): S1 a, b · S2 c · S3 d, g · S4 e · S5 h, k, l, n, r, s, u, x, y · S6–S8 m (98 pages; split by subfolder, metaphilosophy apart) · S9 p · S10 t · S11 the other positioning pages (close affinity, seed ring and others: 33).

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

Runs Thursday night in the cloud (Fable 5.2), after the link check is started (both read-only, no conflict) and after the day's batches are pushed. It is also the sanity check of the day's unattended commits (Jules, 2026-12-22).

Brief (paste into the cloud session):
- **Repo:** as for the link check; read-only; one report file.
- **Model of the review:** the review of 2026-11-23 (`submissions/site-review-2026-11-23.md`): persons, subjects, SPLectrum's own surfaces, outward-facing pages, posts, repo rules; findings sorted into consistency work, breadth and the like. The rules to review against: `CLAUDE.md` and the files it indexes, above all `tone-of-voice/` and `process/` (`tone-of-voice/positioning-section.md` incl. "where the thinking is, not the arguing"; `process/page-structure.md` incl. References and its Detailed rules; `process/working-rules.md`); the reviewer agent's tests in `.claude/agents/reviewer.md`.
- **Part 1, the day's commits:** `git log` for 2026-12-24; for each batch commit, sample its pages (at least one in five) and check the References rule was applied as briefed (`plan/thursday-sweeps/plan.md` section 2), no claims added beyond the page, anchors match, the new person pages (section 7) follow the template and agree with the pages that name them, the ripple links point to the right pages. List any commit that should be reverted or fixed, with the reason.
- **Part 2, the whole site:** the state after the sweeps, by section; what is wrong now (register slips, page-voice verdicts, SPLectrum vocabulary on neutral pages, upward links, broken structure, stale statements, duplicate stories without a home, index entries missing or out of order).
- **Report:** `submissions/site-review-2026-12-24.md`: Part 1 first (per commit: fine / fix / revert), then Part 2 grouped as the 2026-11-23 review was, each finding with the page, the line and a proposed fix; a summary with the three to five things that matter most. Nothing is applied by the review; Jules decides.

## 6. Optional: AI research rounds

The next step of *Why a cathedral* (`plan/why-a-cathedral/plan.md`, `plan/ai/ai-meta-subject.md`): research for the landing on AI in general, generative AI, how networks learn; `submissions/prediction-and-channels.md` alongside.

## 7. New person pages: the strong candidates

From `plan/person-housekeeping/candidates.md`. Jules, 2026-12-22: the strong candidates go on Thursday's programme, both lists, the conditional ones included, as their subjects will be built. 53 pages:

- **Language, meaning and mathematics (13):** Davidson, Tarski, Kripke, Grice, Sapir, Whorf, Humboldt, Hockett, Brouwer, Wigner, Hilbert, Lambek, Harris.
- **Standing of their own (7):** Gödel, Kolmogorov, Poincaré, Feynman, Augustine, Foucault, Neurath.
- **Strands to be built (24):** Heaviside; Zurek, Zeh, David Wallace, Fuchs; McTaggart, Hutton, Huw Price; Parmenides; Haraway, Fleck, Longino; Schutz, Scheler; Vernadsky, Oparin, Robert Rosen; Andy Clark; Williamson; Tajfel, Bowlby, Benedict Anderson; McCarthy; Naur.
- **Language improvement plan (9):** Hymes, Gumperz, Ong, McNeill, Kendon, Fitch, Fedorenko, Pāṇini, Bhartṛhari (Jules, 2026-12-22: the improvement plan is to be done).

Slugs that clash with existing pages: David Wallace (`wallace` is A. R. Wallace), Andy Clark (`clark` is James Clark), Huw Price (`price` is George Price), Benedict Anderson (`anderson` is Philip Anderson); Robert Rosen (Nathan and Walter G. Rosen are named on the site). Each: a research note (`submissions/`, one agent per person) with its cold check, the page in the person template (`process/page-structure.md`; born with References, not Key works), a cold review; then the ripple: the pages that name them link to the new page (reference entries swap the Wikipedia link for the person page). For the 24 whose subject is not built yet, the page stands on its own and the subject links to it when it is built. Names leave the candidates list as their pages are built. Order: the 12 (Davidson done), then the 9, then the 7, then the 24, so the language work's ripple lands first; then the deep research's candidates.

**Brief** (pilot: Davidson, 2026-12-22; `submissions/davidson-research.md` with its cold check, `docs/positioning/persons/d/davidson.md`):
1. **Research note** (researcher, Fable): `submissions/<slug>-research.md`. First: grep `docs/` for the name *and* the person's main ideas, and `submissions/` and `plan/` for earlier research; list every page that names the person, what it attributes and how it links now (the ripple table). Sources: the encyclopedias (SEP, IEP) re-fetched for exact wording and for whose words a line is (encyclopedia author or thinker); primary texts only from lawful copies (`process/working-rules.md`); otherwise quotations as the encyclopedia quotes them, marked. Conflicts of dates and pages: the year the field cites, pages from Crossref or a lawful scan, the conflict recorded. Wikipedia identity checked through the API with pauses (it rate-limits after about ten quick calls); slug clashes checked against `docs/positioning/persons/` titles (see the candidates list). Ends with a page outline in the person template, entries ready to paste (checked against existing entries on the site: one work, one entry text), the ripple list, a persons-index entry, open checks.
2. **Cold check** (researcher): appended to the note; it wins over the body.
3. **Page** (Fable; Opus as fallback): the person template (`process/page-structure.md`), born with References (Detailed rules: own works bold and unlinked; copy existing entry texts; grep `docs/positioning` for an anchor before using it — a clash on another page is fine, anchors are page-local, but the entry text for the same work must match); compact: **900–1,400 words body**, cut in this order if over: examples, secondary pressers, career detail; critics inside each paragraph; a kept dispute never ends on the thinker's reply alone, and a critic comes with the reply where the source gives it; no page-voice verdicts, no SPLectrum vocabulary, no upward links; the opening sentence links the name to the encyclopedia entry (which is also a References entry); quotations attached to the claim their source made (complete a quoted sentence's other half where it turns); name fewer critics and attribute through the encyclopedia where an entry would cost a check without carrying an idea. Persons index: the summary entry and the letter's roster line, in alphabetical place.
4. **Cold review** (reviewer, Fable): against the note as corrected, the re-opened encyclopedias, the pages that name the person, the References rules; fixes applied.
5. **Ripple:** each page that names the person links to the new page (in-text names stay routed to entries; entry author links switch from Wikipedia to the person page; first unlinked mentions linked; a person moved from "External" to the Persons line where a subject keeps such lines); errors found on those pages fixed when a lawful source backs the fix, otherwise queued (`plan/person-housekeeping/queue.md`).
6. **Mechanical checks, scripted:** anchors match (none unused), entries sorted, description ≤155, body word count, page and index return 200 (allow about 40 seconds for the index to rebuild).
7. **Commit** per person or per small batch once the review is clean and fixes applied (authorised for Thursday); remove the name from `plan/person-housekeeping/candidates.md`.

Batches: one research agent per person (several in parallel), then pages; ripple edits to shared pages (How words mean, the hub, landings) one person at a time, never side by side.

## 8. Deep research on the meta subjects (Jules, 2026-12-22: an ideal Thursday activity)

The `/deep-research` skill (several research agents across many sources, one narrative report), given one meta subject at a time. Its output is an improvement report in `plan/improvement-reports/` for discussion, never page backing: anything built from it goes through the researcher and a cold check, and what to take up is decided with Jules (the arrangement follows SPLectrum's view; a field-side report cannot settle it).

- **Coverage checks on the six built meta subjects:** Language first (best known, so the report's quality can be judged), then Cognition, Life, Evolution, Emergence, Metaphilosophy. Input: the hub and its pages (public on splectrum.world). Ask: map the field as its own surveys present it; what it covers that the meta subject does not; where the arrangement or weighting differs from the field's own; missing figures and debates; any lean in the selection.
- **Scoping two planned meta subjects:** AI (next in *Why a cathedral*) and Time (Jules, 2026-12-22: Belonging and Vocabularies left out). Input: the plan file (`plan/ai/ai-meta-subject.md`, `plan/time/time-meta-subject.md`). Ask: map the territory, its fields and principal figures, to scope what to build.

Eight runs: Language, Cognition, Life, Evolution, Emergence, Metaphilosophy, AI, Time. Token-heavy.

**Pilot done (2026-12-22):** Language, report `plan/improvement-reports/language-coverage.md` (notes in `plan/improvement-reports/deep-research/`): specific, sourced, worth running on the rest. Brief for the other seven, as in the Language run: the `/deep-research` skill (anthropic-skills:deep-research), working directory `plan/improvement-reports/deep-research/` (research_notes/<title>/, reports/), four researchers per subject split by angle so they don't overlap (for a built meta subject: its fields grouped into three or four clusters, each comparing the field's own surveys with the site pages, which they read from the repo source under `docs/`), one report writer; the report copied to `plan/improvement-reports/<subject>-coverage.md` (scoping runs: `plan/improvement-reports/<subject>-scoping.md`). Guidance (Jules, 2026-12-22, `tone-of-voice/positioning-section.md`): positioning maps where the thinking is, not the arguing; the use of the keyword gets the emphasis, the study side counts for its ideas, lightly. Asked in each: the field's own map; what it covers that the site doesn't; arrangement and weighting against the field's own; leans; ranked gaps; and an improvement plan (next steps, cheap moves first, use side before study side) written into the meta subject's plan file for discussion; and an initial list of strong person candidates for the steps of that plan (Jules, 2026-12-22), added to `plan/person-housekeeping/candidates.md` and to the new-persons list (the improvement plans are to be done; Jules, 2026-12-22), checked first against existing pages and the list; built in the same new-persons run (deep research runs first); for discussion, not page text. Unattended: run one subject at a time; no site edits.

