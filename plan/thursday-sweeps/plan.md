# Thursday 2026-12-24: the big sweeps

Jules, 2026-12-21: extra usage until the free reset on Friday morning, so Thursday runs as many tasks as possible. Briefs and batch lists are written here before Thursday, so Thursday is pure execution. No scheduled jobs: Jules opens the session. Every batch gets its own cold review; commits on Jules's word.

**Where it stands (2026-12-23, late):** the full-site review is done, all runs (Part 0, Part 3, Part 2: rings, posts, own surfaces, subjects, persons); the report is `submissions/site-review-2026-12-24.md` on `main`. Its fixes by rule are committed and pushed, not deployed: factual fixes on rings and own pages, living persons, about 120 statements wrong on the site's own evidence, the posts' smallest fixes, the References sweep's leftovers. Model pages per type are in `tone-of-voice/standards.md`. Deploy on 2026-12-24 with *Uncovering the Unwalked Path* (Jules). Open: the walk-through of Jules's points (state in the report's summary; next point 12), ring housekeeping (`scheduled-tasks.md`), the points from the finished rebuild rounds, the remaining person candidates.
- Deploy (Jules): the person pages and the queue cleanup wait for it; Friday after the site review is the suggested moment.
- **Thursday starts with:** the full-site review (section 5): Run 1a (Part 0), Run 1b (Part 3), then Part 2 in phases (rings, posts, own surfaces, then subjects and persons).

## Order on the day (Jules, 2026-12-22)

**Unattended** (runs without Jules, in sequence; each batch cold-reviewed). Commits (Jules, 2026-12-22, for Thursday's unattended run): each batch is committed and pushed once its cold review is clean and the fixes are applied, one commit per batch; nothing is deployed until Jules says.
1. **Full-site cold review** (section 5), on the new state: staged, Run 1a (Part 0) and Run 1b (Part 3) first, then Part 2 in phases, one section per run.
2. **New person pages** (section 7): the remaining candidates, after the review.

**Collaborative** (with Jules):
1. **AI research and subject build** (`plan/ai/ai-meta-subject.md`).
2. **Remaining housekeeping** (section 3), optional.

Local: everything runs in this session with background agents; rendering checked on the local server. Batches that touch the same files run one after the other, never side by side.

## Models per task (Jules, 2026-12-21: more Fable, Opus as the fallback)

Fable 5.2 for the judgement-heavy work, falling back to Opus 5.5 if Fable is unavailable, runs out, or a batch comes back weaker.

| Task | Model | Why |
|---|---|---|
| Housekeeping (unnecessary detail, one home per story, See also, one phrasing) | Fable 5.2 (fallback Opus) | cutting and moving text without losing backing |
| Cold review of every batch | Fable 5.2 (fallback Opus) | a fresh reader at least as strong as the writer |
| Full-site cold review (cloud) | Fable 5.2 | the widest judgement of the day |
| New person pages (remaining candidates) | Fable 5.2 (fallback Opus) | a reading of a whole person in the site's person template; research note first, cold check, cold review |
| AI research rounds (optional) | Fable 5.2 (fallback Opus) | sources, exact quotation, the map of a new field |

## 3. Housekeeping

From `plan/person-housekeeping/background-plan.md` (Track A sweeps from the 2026-11-23 review, now the appendix of `submissions/site-review-2026-12-24.md`; Track B person rounds from `plan/person-housekeeping/queue.md`): unnecessary detail (first targets), same story on many pages (one home each), weak See also entries. Batches: to write.

## 5. Full-site cold review

Runs in the cloud (Fable 5.2), read-only, one report. Every batch of 2026-12-22 and 12-23 was cold-reviewed before it was committed; the mechanical References checks ran as a script over all 689 positioning pages (fixes in 43cc59b) and the links were checked site-wide (fixes in 6fa9b2f), so the review spends its judgement on what a script cannot see.

**Staged** (Jules, 2026-12-23): a full read of every page in one session would cost many times the rest of the day's work, since the site is about 946,000 words (persons 520k, subjects 277k, the rest about 150k). So Run 1 reads for direction and reviews the plans, then Part 2 reviews the site in phases, one section per run, as far as the budget stretches. Every run writes to the same report; later runs read the report's Part 0 summary instead of redoing Part 0. The report can be read after any run.

**Rules and model, for every run:** the review of 2026-11-23 (its open items now the appendix of `submissions/site-review-2026-12-24.md`) as the model for grouping findings; the rules in `CLAUDE.md` and the files it indexes, above all `tone-of-voice/` and `process/` (`tone-of-voice/positioning-section.md` incl. "where the thinking is, not the arguing"; `process/page-structure.md` incl. References and its Detailed rules; `process/working-rules.md`; `process/organic-ecosystem.md`, the more recent wins); the reviewer agent's tests in `.claude/agents/reviewer.md`. Repo: `splectrum/the-world-of-splectrum`, branch `main`; nothing edited but the report.

**Run 1a: Part 0, the project first** (Jules, 2026-12-22, widened 2026-12-23). Read, so findings are judged against the project's direction, not only against rules:
- *Where it is:* `docs/index.md`, `docs/about.md`, `docs/seed/`, `docs/reality/`, `docs/language/`, `docs/real-life/`, `docs/engineering/`, `docs/haicc.md`, `docs/p2p.md` (~52k words).
- *Where it wants to go:* `scheduled-tasks.md` (the open strands), the plan files and their improvement reports (`plan/<topic>/`, reports as `*-coverage.md` and `*-scoping.md`; the subjects audit and missing-subjects report in `plan/subjects/`), `plan/person-housekeeping/candidates.md` (~82k).
- *Being thought through:* the captures in `submissions/` (the files not ending in `-research.md`, except the 2026-11-23 review): open thinking not yet on the site (~33k).
- *How it got here:* the posts published or set `ready` (`docs/_posts/`, date up to the run, `status: ready` or published), in date order; posts with `status: draft` and those parked on 2030 dates are left out (drafts are Jules's, `process/drafted-posts.md`) (~56k).
- *Output:* the report's opening: a short summary in three parts (where SPLectrum is; where it wants to go; how the thinking moved: what came early, what was revised, where the current threads came from), and a map of which captures and which posts bear on which open strand.

**Run 1b: Part 3, the planned work.** Reads the Part 0 summary and map, then the planned work itself: `scheduled-tasks.md`, the plan files and reports, the captures, `plan/person-housekeeping/queue.md` and the research notes in `submissions/` (`*-research.md`). Looks for overlaps (the same item owned twice, e.g. social cognition in two reports; a capture and a plan file on one question), conflicts (a step or flag against a rule or a later decision), stale items (entries and queue flags the site has overtaken), research notes whose strand no longer needs them, and ordering (dependencies between plans, e.g. AI and cognition sharing connectionism; the being-and-becoming doorway taking tense from time). Read-only; Jules decides what changes.

**Part 2, the site, in phases** (order: Jules, 2026-12-23). One section per run; Jules says after each phase whether the next one runs:

| Phase | Section | Size |
|---|---|---|
| 2a | Positioning rings: `positioning/seed/`, `close-affinity/`, `wider-landscape/` | ~32 pages, ~27k words |
| 2b | Posts published or ready (`_posts/`): the checklist (`posting-guide.md`), voice, links; direction comes from Part 0 | ~78 posts, ~56k words |
| 2c | SPLectrum's own surfaces: home, about, `seed/`, `reality/`, `language/`, `real-life/`, `vocabulary/`, `tools/`, `engineering/`, `haicc.md`, `p2p.md` | ~120 pages, ~57k words |
| 2d | Subjects (`positioning/subjects/`), split by meta subject if one run cannot hold it | 276 pages, ~277k words |
| 2e | Persons (`positioning/persons/`), by letter groups; the new person pages of 2026-12-22 by the same standard as all | 380 pages, ~520k words |

For each section: what is wrong now (register slips, page-voice verdicts, SPLectrum vocabulary on neutral pages, upward links, broken structure, stale statements, duplicate stories without a home, index entries missing or out of order), and statements stale against a later post (a page still saying what an early post said where a later post moved on; the more recent wins). Each finding is marked **new**, **already planned** (pointer to the plan or report) or **being thought through** (pointer to the capture); the new ones lead.

**Report:** `submissions/site-review-2026-12-24.md`: Part 0's summary and map; Part 3; a Part 2 heading with one subsection per phase, filled as the phases run (new findings first, then being thought through, then already planned, grouped as the 2026-11-23 review was). Each finding gives the page, the line and a proposed fix. Each run updates the summary at the top with the three to five things that matter most so far, and says which runs are done. Nothing is applied by the review; Jules decides.

## 6. Optional: AI research rounds

The AI doorway (`plan/ai/ai-meta-subject.md`): research for the landing on AI in general, generative AI, how networks learn; with the prediction-and-channels leads carried in the AI plan (§7).

## 7. New person pages

Still to come (Jules, 2026-12-22: the remaining persons are done later, after the site review): the candidates from the other coverage and scoping checks (the strand groups in `plan/person-housekeeping/candidates.md`), in the priority order Jules set: those named by two or more reports first (Evan Thompson, Jablonka, Hadot, Herbert Simon), then the rest, as the reports' improvement plans need them. The brief below stands for them.

**Brief** (pilot: Davidson, 2026-12-22, `docs/positioning/persons/d/davidson.md`; its research note with the cold check, a model of the format, is in git at 95cad7a, `submissions/davidson-research.md`):
1. **Research note** (researcher, Fable): `submissions/<slug>-research.md`. First: grep `docs/` for the name *and* the person's main ideas, and `submissions/` and `plan/` for earlier research; list every page that names the person, what it attributes and how it links now (the ripple table). Sources: the encyclopedias (SEP, IEP) re-fetched for exact wording and for whose words a line is (encyclopedia author or thinker); primary texts only from lawful copies (`process/working-rules.md`); otherwise quotations as the encyclopedia quotes them, marked. Conflicts of dates and pages: the year the field cites, pages from Crossref or a lawful scan, the conflict recorded. Wikipedia identity checked through the API with pauses (it rate-limits after about ten quick calls); slug clashes checked against `docs/positioning/persons/` titles (see the candidates list). Ends with a page outline in the person template, entries ready to paste (checked against existing entries on the site: one work, one entry text), the ripple list, a persons-index entry, open checks.
2. **Cold check** (researcher): appended to the note; it wins over the body.
3. **Page** (Fable; Opus as fallback): the person template (`process/page-structure.md`), born with References (Detailed rules: own works bold and unlinked; copy existing entry texts; grep `docs/positioning` for an anchor before using it — a clash on another page is fine, anchors are page-local, but the entry text for the same work must match); compact: **900–1,400 words body**, cut in this order if over: examples, secondary pressers, career detail; critics inside each paragraph; a kept dispute never ends on the thinker's reply alone, and a critic comes with the reply where the source gives it; no page-voice verdicts, no SPLectrum vocabulary, no upward links; the opening sentence links the name to the encyclopedia entry (which is also a References entry); quotations attached to the claim their source made (complete a quoted sentence's other half where it turns); name fewer critics and attribute through the encyclopedia where an entry would cost a check without carrying an idea. Persons index: the summary entry and the letter's roster line, in alphabetical place.
4. **Cold review** (reviewer, Fable): against the note as corrected, the re-opened encyclopedias, the pages that name the person, the References rules; fixes applied.
5. **Ripple:** each page that names the person links to the new page (in-text names stay routed to entries; entry author links switch from Wikipedia to the person page; first unlinked mentions linked; a person moved from "External" to the Persons line where a subject keeps such lines); errors found on those pages fixed when a lawful source backs the fix, otherwise queued (`plan/person-housekeeping/queue.md`).
6. **Mechanical checks, scripted:** anchors match (none unused), entries sorted, description ≤155, body word count, page and index return 200 (allow about 40 seconds for the index to rebuild).
7. **Commit** per person or per small batch once the review is clean and fixes applied (authorised for Thursday); remove the name from `plan/person-housekeeping/candidates.md`; close the task (`process/page-done.md` step 6): the research note goes once its open flags are resolved or carried into the queue with the wording they need.

Batches: one research agent per person (several in parallel), then pages; ripple edits to shared pages (How words mean, the hub, landings) one person at a time, never side by side.
