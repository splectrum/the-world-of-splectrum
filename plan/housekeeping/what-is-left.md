# What is left to do

Written 2026-12-25, when the site-wide rework of the person and subject pages was closed as a project. All 378 person pages and all but 24 of the subject pages have been reworked; the site went live the same day (commit fb0186bb). What remains is ongoing housekeeping: small batches, in any order Jules likes. An item leaves this file when it is done.

Beside this file:

- `pages-to-rework.md`: the pages, with their faults, heaviest first.
- `ideas-on-two-pages.md`: ideas that two or more pages tell at the same length, with a proposal for the page that carries them; filled during the quality review, done later.
- `points-for-jules.md`: wording on Jules's own pages, choices, and sources to ask for.
- `darwinism-review.md`: the review of three Darwinism pages, ready to be applied.
- `notes/`: the checked facts for pages that are still on the list. A note goes when its page is done.
- `tools/`: scripts and the briefs for the agents.

Notes, reports and reviews of finished work are in git at fb0186bb.

## 1. Pages

The quality review runs through the person pages letter by letter; all letters are done. The subjects follow from A to Z; A, B and two pages of C are done, and the rest of C is next, on Jules's word (`reviews/quality-review-2026-12.md`, `scheduled-tasks.md`).

1. **23 subject pages not yet reworked** (`pages-to-rework.md`). None needs a full rewrite by its score, but the Darwinism review found one that does: *The mechanism*. Suggested batches:
   - Darwinism: *The mechanism*, *Common descent*, *Integration with genetics*, the landing. The review is ready for all but *Integration with genetics*.
   - Philosophy of history: *Critiques of progress*, *Historical time*.
   - Evolution: *Cosmic evolution*, *The criterion*, *Mineral evolution*, *Cultural evolution*, *The word*.
   - Kafka, Git, URI, XPath: eleven pages. All stay, since engineering leans on them. For Kafka and Git a light repair was proposed and not yet agreed. Check against the current versions: Kafka's queues and follower reads, Git 3.0 (SHA-256, reftable), the sale of Confluent to IBM, the adoption figures. With them a reference check of the four older Avro pages.
   - The landing of *Music and meaning*.
2. **74 person pages and 3 subject pages that lost something** (`pages-to-rework.md`). Beauvoir, Latour, Humboldt, Ghiselin and Di Paolo come first.
3. **Pages with much quotation.** More than fifteen per cent of the text is quotation on 20 subject pages. Heaviest: *Mathematics as language* (41), *Natural and formal languages* (37), *How words mean* (34), *Signals and codes* (33), *Functional and cognitive linguistics* (31), *Category theory of language* (30), *Psycholinguistics* and *Mineral evolution* (27), *Enriched category theory* (26). Most were never screened for this.

## 2. Small slips

- `persons/p/price`: a semicolon before "The debate over group selection". `persons/o/oparin`: the same before "Other answers".
- `persons/s/sapir`: "Sapir wrote in 1929a" twice in a row.
- `subjects/p/process-philosophy`: "keeps process philosophy in the running".
- `subjects/e/evolution/biology`: Van Valen "defined" evolution in 1973; there it is put as a plausible argument, the flat definition is in "Energy and evolution" (1976).
- `subjects/index`: "each looks at one subject across all the fields that use it" does not fit every meta subject.
- `subjects/u/uri/index`: the description is 164 characters, the limit is 160.
- `subjects/d/darwinism/the-mechanism` and `subjects/k/kafka/distribution-and-durability` have no opening paragraph above the first heading (they are on the list of pages).
- The seed vocabulary entry on Merleau-Ponty and the ring *Epistemology* ("not in correspondence to a ready-made reality alone", said of Peirce and Rorty together): look once whether link and wording still fit.
- The post of 2026-04-11 uses David Wheeler's first assembler and does not link his page.

## 3. Come back to

- **Friston**: his page has none of the disputes that the pages on enactivism and ecological psychology tell (Bruineberg and others 2016, Raja and others 2021, Di Paolo and others 2022).
- **Barabási**: Broido and Clauset on scale-free networks (2019) is missing.
- **Autopoiesis**: Teubner and Bhaskar are named without a work.
- **Cosmopolitics**: that Stengers "disclaims any connection to Kant" has no source beyond the entry it cites; check.
- **Trivers**: the page gives his death as 12 March 2026; one review had 2025. Check at the source.
- **One home for one story.** No subject page holds the interpretations of quantum mechanics (the measurement problem and many worlds are told on five person pages), nor cybernetics.
- **Time**: a page on the arrow of time waits for the Time doorway.
- **Assembly theory** stops at 2025.
- **27 persons are linked from no page but other person pages**: Benedict Anderson, Kenneth Burke, DeWitt, Dirac, Faraday, Feynman, Gause, Ghiselin, Heaviside, Hutchinson, Hymes, Kendon, MacArthur, Malthus, McNeill, McTaggart, T. H. Morgan, Ong, Pāṇini, Pauli, George Price, Solé, Tajfel, Tulving, Vrba, John Wheeler, and Sapolsky's lecture page. None is dropped; each gets its link when a subject that uses the person is touched.

## 4. Sections not yet reviewed for tone of voice

In the order agreed for the review:

1. **Rings** (about 32 pages), with the ring housekeeping in `scheduled-tasks.md`.
2. **Seed** (12), then **Reality** (10).
3. **Language, Vocabulary, Tools** (about 25).
4. **Real Life** (15). First its guidance: `tone-of-voice/real-life-section.md` is out of date.
5. **Engineering** (57).
6. **Blog** (78 posts): report only.

On rings, seed and reality, wording that interprets goes to Jules one point at a time. The findings of the site review on these sections are in `reviews/site-review-2026-12-24.md`, parts 2a to 2c.

## 5. Not checked at the source

- Many books behind the person and subject pages were not open. Statements on them rest on encyclopedias, abstracts, reviews or later papers, and the references mostly say so. What was not opened, batch by batch, is in the old report (`git show fb0186bb:plan/tov-review/report.md`, search "not opened").
- On the person pages of batches 22 to 32 the last corrections, made after the second check, were not checked again.
- Single quotations and facts still to check: `plan/person-housekeeping/queue.md`. Its flags are older than the rework, so look at the present page first.

## How to work

**A batch** is about four to twelve pages. Pages are written with Opus, not Sonnet; the reviewer runs on Fable, the researcher on Opus (`.claude/agents/`). Working files go in `plan/housekeeping/work/<batch>/`, which stays out of the commits and is deleted when the batch is done.

1. **Inbound.** `tools/inbound.py` (persons) or `tools/inbound_subjects.py` (subjects) writes every passage on the site that leans on the page.
2. **Review and research, side by side.** A reviewer says what the rework must do; a researcher writes one note per page with checked facts and references ready to paste. The briefs are `tools/briefs.md` (persons) and `tools/briefs-subjects.md`. For a small fix the review is enough.
3. **Write.** Then `tools/refs.py` (rebuilds the references), `tools/link_authors.py`, `tools/check_refs.py`. Person pages can be put in place from a draft with `tools/rework.py`; `tools/place.sh` runs it with `letters.py` and `check.py`. Freeze a copy in `frozen/`.
4. **Check.** Reviewer for voice, researcher for sources, about six pages each. Do not edit while they read.
5. **Correct**, then `tools/changed.py <batch folder>` and a second check of the changed sentences by the same agents. Do not skip it: corrections bring in new faults every time, mostly a "he" or "this" that points at the wrong person.
6. **Linking pages.** Search `docs/` for the name and the reworked ideas, and bring other person and subject pages into line. Posts, seed, rings, reality and vocabulary: only a point in `points-for-jules.md`.
7. **Close.** Take the page off its list, delete its note, commit and push on Jules's word.

**What went wrong most often:**

- The page argues or judges in its own voice. In a dispute "they hold" is needed in every sentence, not once per paragraph.
- Critics are unnamed or missing; terms are not explained.
- A point is credited to the wrong year or book: a preface, a later edition.
- A claim taken from an abstract says the opposite of the paper.
- The errors sit in the short glosses of technical terms; compare them with the site's own page on the term.
- An example of our own beside an author's name reads as the author's.
- *Light* is not to be trusted: four of the first twelve light pages needed a rewrite.
- When a page is removed: move every link first, keep what SPLectrum's own pages quote, then remove; no redirects. Look for its name in `process/keyword-doorways.md` and `tone-of-voice/standards.md`.
