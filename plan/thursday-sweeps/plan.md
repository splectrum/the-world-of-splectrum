# Thursday 2026-12-24: the big sweeps

Jules, 2026-12-21: extra usage until the free reset on Friday morning, so Thursday runs as many tasks as possible. Pilots on Tuesday morning (2026-12-22), after the language work in progress; their briefs and batch lists are written here before Thursday, so Thursday is pure execution. No scheduled jobs: Jules opens the session. Every batch gets its own cold review; commits on Jules's word.

**Where it stands (2026-12-22, after the language round was committed and deployed, ddfeb0c):** next is the pilots, not yet started:
1. **References pilot:** three person pages and one subject page converted to the References rule (`process/page-structure.md`; Key works dissolved into References, names tied to works routed through entries). One page run on Fable 5.2 and one on Opus 5.5, to settle the model for the sweep. Jules checks the result; then the brief and the batch list (about 12–15 batches, disjoint files) are written into section 2.
2. **Subjects pilot:** the index design (how `/positioning/subjects/` reads a summary from each subject's front matter; meta subjects first; the A–Z folded like the persons index) and three or four subjects with their summary in front matter, used as index entry and page opening. Jules checks; then brief and batches into section 1.
3. Then the briefs for housekeeping (section 3) and the person pages (section 7: research note per person, cold check, page, review, ripple) and the cloud briefs (sections 4 and 5).

## Order on the day

Local (Jules, 2026-12-21): the subjects restructure, References and housekeeping, in this session with background agents; rendering checked on the local server. Batches that touch the same files run one after the other, never side by side. Person pages are touched by both References and housekeeping, so those two run in sequence.

1. **Subjects:** restructure and References together, one batch at a time (each batch a disjoint set of subject pages).
2. **Persons: References.**
3. **Persons: housekeeping.**
4. **Link check** and 5. **full-site cold review**: Thursday night, in the cloud (Jules, 2026-12-21), after the day's batches are committed and pushed, so both see the new state. Both are read-only and each writes one report file; their fixes are applied locally afterwards.
6. **New person pages:** the strong candidates (section 7), new files, so they can run beside the persons batches; the ripple (linking them from the pages that name them) after the subjects and References batches, so it doesn't collide.
7. **Deep research on the meta subjects** (section 8): one run at a time, beside the sweeps (read-only, writes captures to `submissions/`).
8. **Optional:** the AI research rounds, if quota remains.

The language subsections (philosophy of language, formal languages and computing, mathematics) run beside these if not finished before; they touch other files.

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

Task-list entry *References sweep*; the rule in `process/page-structure.md` (References at the bottom of the page; References replace Key works as pages are touched). Size: 325 person pages, about 270 subject pages; 330 carry Key works, 11 have References. Pilot: three person pages and one subject page. Brief and batches (about 12–15): to write after the pilot.

## 3. Housekeeping

From `plan/person-housekeeping/background-plan.md` (Track A sweeps from `submissions/site-review-2026-11-23.md`; Track B person rounds from `plan/person-housekeeping/queue.md`): unnecessary detail (first targets), same story on many pages (one home each), weak See also entries, persons nothing links to; site consistency, one phrasing (`plan/language/phrasing-glossary.md`). Batches: to write.

## 4. Link check across the site

Every external link (Wikipedia, DOIs, open copies) tested for rot, redirects and wrong targets; a fix list, applied after. Runs Thursday night in the cloud, after the References batches are pushed, so it covers their new links. Read-only; writes a report (fix list) to `submissions/`; fixes applied locally afterwards.

## 5. Full-site cold review

Like the review of 2026-11-23 (`submissions/site-review-2026-11-23.md`), on the state after the sweeps: refills the backlog with what is wrong now. Runs Thursday night in the cloud, after the day's batches are pushed; read-only, one report to `submissions/`.

## 6. Optional: AI research rounds

The next step of *Why a cathedral* (`plan/why-a-cathedral/plan.md`, `plan/ai/ai-meta-subject.md`): research for the landing on AI in general, generative AI, how networks learn; `submissions/prediction-and-channels.md` alongside.

## 7. New person pages: the strong candidates

From `plan/person-housekeeping/candidates.md`. Jules, 2026-12-22: the strong candidates go on Thursday's programme, both lists, the conditional ones included, as their subjects will be built. 44 pages:

- **Language, meaning and mathematics (13):** Davidson, Tarski, Kripke, Grice, Sapir, Whorf, Humboldt, Hockett, Brouwer, Wigner, Hilbert, Lambek, Harris.
- **Standing of their own (7):** Gödel, Kolmogorov, Poincaré, Feynman, Augustine, Foucault, Neurath.
- **Strands to be built (24):** Heaviside; Zurek, Zeh, David Wallace, Fuchs; McTaggart, Hutton, Huw Price; Parmenides; Haraway, Fleck, Longino; Schutz, Scheler; Vernadsky, Oparin, Robert Rosen; Andy Clark; Williamson; Tajfel, Bowlby, Benedict Anderson; McCarthy; Naur.

Slugs that clash with existing pages: David Wallace (`wallace` is A. R. Wallace), Andy Clark (`clark` is James Clark), Huw Price (`price` is George Price), Benedict Anderson (`anderson` is Philip Anderson); Robert Rosen (Nathan and Walter G. Rosen are named on the site). Each: a research note (`submissions/`, one agent per person) with its cold check, the page in the person template (`process/page-structure.md`; born with References, not Key works), a cold review; then the ripple: the pages that name them link to the new page (reference entries swap the Wikipedia link for the person page). For the 24 whose subject is not built yet, the page stands on its own and the subject links to it when it is built. Names leave the candidates list as their pages are built. Order: the 13, then the 7, then the 24, so the language work's ripple lands first. Brief and batches: after the pilot on 2026-12-22.

## 8. Deep research on the meta subjects (Jules, 2026-12-22: an ideal Thursday activity)

The `/deep-research` skill (several research agents across many sources, one narrative report), given one meta subject at a time. Its output is a capture in `submissions/` for discussion, never page backing: anything built from it goes through the researcher and a cold check, and what to take up is decided with Jules (the arrangement follows SPLectrum's view; a field-side report cannot settle it).

- **Coverage checks on the six built meta subjects:** Language first (best known, so the report's quality can be judged), then Cognition, Life, Evolution, Emergence, Metaphilosophy. Input: the hub and its pages (public on splectrum.world). Ask: map the field as its own surveys present it; what it covers that the meta subject does not; where the arrangement or weighting differs from the field's own; missing figures and debates; any lean in the selection.
- **Scoping two planned meta subjects:** AI (next in *Why a cathedral*) and Time (Jules, 2026-12-22: Belonging and Vocabularies left out). Input: the plan file (`plan/ai/ai-meta-subject.md`, `plan/time/time-meta-subject.md`). Ask: map the territory, its fields and principal figures, to scope what to build.

Eight runs: Language, Cognition, Life, Evolution, Emergence, Metaphilosophy, AI, Time. Token-heavy; Language first decides whether the rest are worth running.

