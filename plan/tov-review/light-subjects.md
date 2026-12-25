# Light subject pages

The subject pages rated *light* in `submissions/site-review-2026-12-24.md`, part 2d (the *Per page* paragraph of each run), reworked in batches of twelve. Jules, 2026-12-25: one batch, commit, push, stop; the context is cleared between batches. No deploy.

## Where it stands

- **Batch 1** (2026-12-25), done and pushed: the aesthetics landing and *The counter-current*, autopoiesis, the Avro landing, basal cognition, behaviourism, biosemiotics, constructivism, cosmopolitics, dialogism, *What is category theory*, `cognition/philosophy/biology`.
- **Batch 2** (2026-12-25), done and pushed: `a/assembly-theory/` (`index`, `the-conceptual-move`, `the-biosignature-claim`, `time-as-object`, `the-algorithmic-information-theory-debate`, `the-mineral-exchange`, `development`) and `c/complex-adaptive-systems/` (`index`, `formation-and-roots`, `core-concepts`, `methodologies`, `applications`).
- **From here on the order is by rework required, not by run** (Jules, 2026-12-25): `submissions/rework-priority-2026-12-25.md`, section 2 for the 102 pages not yet reworked, section 3 for the pages written by Sonnet. First the ten rewrites, then the substantial ones, then the person pages at the head of section 3; targeted fixes last.
- **Batch 3** (2026-12-25, `work/s14`), done and pushed: the ten rewrites and *Emergence: the paradigm cases*: `t/thermodynamics/index`, `y/yogacara`, `e/emergence/the-types`, `the-sortings`, `the-paradigm-cases`, `u/ubuntu`, `l/life/definitions`, `m/metaphysics/the-disclosive-branch`, `the-genealogical-branch`, `s/semiotics`, `l/language/music-and-meaning/expectation-prediction-and-the-brain`. Jules: the emergence sorting pages are rewritten neutrally, prose on the types that matter in the literature instead of the table.
- **Metaphilosophy** (2026-12-25, `work/s15`), done and pushed: the 84 pages by tradition replaced by twelve by idea; see `metaphilosophy-rework.md` and the report.
- **Batch 4**, not started, waits for Jules's word: the first twelve of section 2 of the priority list as brought up to date, from *Ecological psychology* (73) down. 54 pages are left there, 28 of them substantial. Beside them some twenty pages outside metaphilosophy are more than 15 per cent quotation (language, evolution, category theory); most were not screened.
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
