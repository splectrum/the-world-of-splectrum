# Light subject pages

The subject pages rated *light* in `submissions/site-review-2026-12-24.md`, part 2d (the *Per page* paragraph of each run), reworked in batches of twelve. Jules, 2026-12-25: one batch, commit, push, stop; the context is cleared between batches. No deploy.

## Where it stands

- **Batch 1** (2026-12-25), done and pushed: the aesthetics landing and *The counter-current*, autopoiesis, the Avro landing, basal cognition, behaviourism, biosemiotics, constructivism, cosmopolitics, dialogism, *What is category theory*, `cognition/philosophy/biology`.
- **Batch 2** (2026-12-25), done and pushed: `a/assembly-theory/` (`index`, `the-conceptual-move`, `the-biosignature-claim`, `time-as-object`, `the-algorithmic-information-theory-debate`, `the-mineral-exchange`, `development`) and `c/complex-adaptive-systems/` (`index`, `formation-and-roots`, `core-concepts`, `methodologies`, `applications`).
- **Batch 3**, not started, waits for Jules's word. The rest of the 2d-1 *light* list, twelve pages:
  - `d/darwinism/`: `index`, `the-mechanism`, `common-descent`, `integration-with-genetics`, `after-the-synthesis`. The review before the rework is already done for the first three: `work/s13/review.md`.
  - `d/domain-specific-languages/`: `index`, `history`, `classification-axes`, `internal-dsls`, `external-dsls`, `language-workbenches`, `design-considerations`
- After that: runs 2d-2 to 2d-5. The ratings are older than some rebuilds: a page already reworked is left out.

## How a batch goes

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
