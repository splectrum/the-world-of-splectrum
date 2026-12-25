# Light subject pages

The subject pages rated *light* in `submissions/site-review-2026-12-24.md`, part 2d (the *Per page* paragraph of each run), reworked in batches of twelve. Jules, 2026-12-25: one batch, commit, push, stop; the context is cleared between batches. No deploy.

## Where it stands

- **Batch 1** (2026-12-25), done and pushed: the aesthetics landing and *The counter-current*, autopoiesis, the Avro landing, basal cognition, behaviourism, biosemiotics, constructivism, cosmopolitics, dialogism, *What is category theory*, `cognition/philosophy/biology`.
- **Batch 2** (2026-12-25), done and pushed: `a/assembly-theory/` (`index`, `the-conceptual-move`, `the-biosignature-claim`, `time-as-object`, `the-algorithmic-information-theory-debate`, `the-mineral-exchange`, `development`) and `c/complex-adaptive-systems/` (`index`, `formation-and-roots`, `core-concepts`, `methodologies`, `applications`).
- **From here on the order is by rework required, not by run** (Jules, 2026-12-25): `submissions/rework-priority-2026-12-25.md`, section 2 for the 102 pages not yet reworked, section 3 for the pages written by Sonnet. First the ten rewrites, then the substantial ones, then the person pages at the head of section 3; targeted fixes last.
- **Batch 3** (2026-12-25, `work/s14`), done and pushed: the ten rewrites and *Emergence: the paradigm cases*: `t/thermodynamics/index`, `y/yogacara`, `e/emergence/the-types`, `the-sortings`, `the-paradigm-cases`, `u/ubuntu`, `l/life/definitions`, `m/metaphysics/the-disclosive-branch`, `the-genealogical-branch`, `s/semiotics`, `l/language/music-and-meaning/expectation-prediction-and-the-brain`. Jules: the emergence sorting pages are rewritten neutrally, prose on the types that matter in the literature instead of the table.
- **Metaphilosophy** (2026-12-25, `work/s15`), done and pushed: the 84 pages by tradition replaced by twelve by idea; see `metaphilosophy-rework.md` and the report.
- **Domain-specific languages** (2026-12-25, `work/s17`), done and pushed: eight pages condensed to three on Jules's word: the subject page, *Making a domain-specific language* (new), and *Notation beyond software* (unchanged); see the report.
- **Thermodynamics** (2026-12-25, `work/s18`), done and pushed: `the-laws-and-the-reduction`, `black-holes`, `the-working-subject` and `the-quantum-regime` rewritten in place; the Boltzmann–Gibbs dispute moved to `what-entropy-is`. `information-and-computation` was left; a page on the arrow of time waits for the Time doorway.
- **Translation theory** (2026-12-25, `work/s19`), done and pushed: seven pages regrouped to five: the landing, *The foreign and the home* (with *The words or the sense* taken in), *Equivalence and purpose* (new address; *Equivalence and its limits* and *Target and purpose*), *The original and the untranslatable*, *Machine translation*; see the report.
- **Assembly theory** (2026-12-25, `work/s20`), done and pushed: nine pages regrouped to four: the landing, *The theory*, *A sign of life?*, *Is it new?*; see the report.
- **Complex adaptive systems** is **next** (agreed by Jules, 2026-12-25; `work/s21`): eight pages to four. The landing. *Ideas and roots* (*Core concepts*, *Formation and roots*, *Key persons*, the persons told with their ideas). *Methods and uses* (*Methodologies*, *Applications*). *Disputes and neighbours* (*Contested receptions*, *Adjacent traditions*). The seven old pages other than the landing are deleted likewise.
- **Kafka, Git, Avro**: all pages stay, since they matter for engineering (Jules, 2026-12-25). A light repair in one small batch was proposed, not yet agreed: Kafka landing, streaming-and-ecosystem, distribution-and-durability; Git landing, ecosystem-and-adoption, refs-and-history, small touches on the-object-model; reference check of the four Avro pages of May.
- **Batch 4**, after these, not started; proposed to Jules 2026-12-25, waits for Jules's word. Eight pages, those closest to the site's own themes: `m/metaphysics/the-critical-branch` and `the-deflationary-branch` (as the disclosive and genealogical branches were done), `e/ecological-psychology`, `e/enactivism`, `p/philosophy-of-organism`, `r/rasa`, and the landings `e/evolution/index` and `p/pluralism/index` (short opening and one list). Working folder `work/s16`.
- **Batch 5**, after it, seven pages: `e/evolution/progress-and-direction`, `time-evolution`; `l/language/biology/animal-communication`, `l/language/music-and-meaning/formalism-and-expression`; `h/hermeneutics/the-general-turn`; `p/philosophy-of-history/the-critical-tradition`; `d/darwinism/after-the-synthesis` (review of three other Darwinism pages: `work/s13/review.md`).
- **After the substantial pages** (15 left): 21 with targeted fixes in section 2, then the Sonnet-written person pages at the head of section 3 (Beauvoir, Latour, Humboldt, Ghiselin, Di Paolo first).
- The faults that recur on the substantial pages: the page argues or judges in its own voice (nearly all); critics missing or unnamed, too few sources, terms unexplained (about half each). Where sources are few, a researcher's note comes before the writing.
- Beside the list, some twenty pages outside metaphilosophy are more than 15 per cent quotation (language, evolution, category theory); most were not screened.
- Reviews already done for later use: three Darwinism pages, `work/s13/review.md`.

## How a batch goes

Models (Jules, 2026-12-25): pages are written with Opus, not Sonnet (a blind comparison of first drafts: `submissions/rework-priority-2026-12-25.md` followed from it); the reviewer runs on Fable, the researcher on Opus, as set in `.claude/agents/`.

Paths under `docs/positioning/subjects/`. Working files go in a new folder `work/sNN/` (batch 1 was `s11`).

1. Inbound files: `python3 plan/tov-review/tools/inbound_subjects.py plan/tov-review/work/sNN/inbound <pages>`.
2. Review before the rework: a reviewer agent, `tools/briefs-subjects.md` §1.
3. Rework in the main conversation; rebuild References with `tools/refs.py`; freeze copies to `work/sNN/frozen/`.
4. Checks: reviewer (§2) and researcher (§3), then corrections, then the second check (§4) by the same agents.
5. Bring linking pages, `report.md`, this file and `scheduled-tasks.md` up to date; commit, push to `origin` and `github`; stop.

## Lessons of batch 1

- *Light* is not to be trusted: four of twelve needed a rewrite. Let the review decide.
- References copied from a person page come without the person link, and year letters (2005a) may not match. Check both.
- A replacement script that removes a passage can take a reference or anchor with it: check every `#id` and every entry after the last edit.
- New references written from memory need the source check.

## Lessons of batch 2

- A page that appears in an earlier subject batch's commit may only have been edited as a linking page: look at the diff before leaving it out.
- Scientific disputes drift into page voice: "they hold" is needed on each sentence of an argument, not once per paragraph.
- A quotation or claim carried from an abstract can say the opposite of the paper's body (the mineral exchange).
- A short gloss of a technical term (phase transition, *assembly*) is where the errors were; check it against the site's page on that term.

## Lessons of batch 3

- A research note before the writing pays for a page with few sources: four researchers, one note for each page, checked facts with ready entries. The source check afterwards then found mostly drift from the note.
- After `tools/refs.py` run `tools/link_authors.py` (author links, year letters) and `tools/check_refs.py` (ids, links, descriptions, working marks). `tools/changed.py work/sNN` writes the changed sentences for the second check.
- Where a dispute is told on several pages of a bundle, decide first which page holds the definition, which the argument and which the example.
- An example of one's own next to an author's name reads as the author's. Say whose it is, or keep it apart.
- Check that a point cited from a year is in that year's work: a preface, a later edition or another book of the same author was the commonest wrong credit.

## Order of work in batches 3 and metaphilosophy, to keep

1. Folder `work/sNN/` with `inbound/`; reviewer (§1) and researchers at the same time, one note per page (`research-*.md` or `notes-*.md`) with checked facts and entries ready to paste.
2. Write; `tools/refs.py <page> <note> <old version> <person pages>`; `tools/link_authors.py`; `tools/check_refs.py`; freeze copies to `frozen/` (path without `docs/positioning/`, slashes as hyphens).
3. Reviewer (§2) and researcher (§3), about six pages each. Do not edit while they read.
4. Corrections by a script of exact replacements; then `tools/changed.py work/sNN` (needs `groups.txt`: `A: word word`) and the second check by the same agents.
5. The second check finds faults that the corrections brought in, every time: mostly a "he", "it" or "his" that points at the wrong person after an insertion. Do not skip it.
6. When pages are replaced or removed: move every link first, look at what the SPLectrum pages and posts quote and keep the backing, then `git rm`; no redirects (posting guide). Name the pages in `process/keyword-doorways.md`, `tone-of-voice/standards.md` and the priority list.
