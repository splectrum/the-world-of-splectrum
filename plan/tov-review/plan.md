# Tone-of-voice review of the whole site

Jules, 2026-12-24. Every section is reviewed for tone of voice and form only, one section at a time, and every page that fails is rebuilt where possible. Why: in the rebuild rounds of 2026-12-23 source checks took the place of the tone-of-voice review and the pages drifted from the template. Results and recommendations: `report.md` beside this file. Finished steps leave this file.

**Now:** the person pages are all done (2026-12-24, batch 32): the 160 rebuilt ones, Gould, and the older ones. Each batch is committed and pushed. Not deployed.

**Next:** `light-subjects.md` is the place to start: what is done, the next batch, how a batch goes. The 62 substantial subject pages, five batches of the others and the condensing of metaphilosophy (84 pages to twelve by idea), of domain-specific languages (eight to three), four thermodynamics pages and the regrouping of translation theory (seven pages to five), of assembly theory (nine to four) and of complex adaptive systems (eight to four) are done and pushed (2026-12-25). The order of the rest is `submissions/rework-priority-2026-12-25.md`: 24 subject pages, none of them substantial any more (21 need targeted fixes), then the person pages written by Sonnet. Pages are written with Opus; the reviewer runs on Fable, the researcher on Opus. `work/status.md` (local, not committed) has the running notes; points for Jules are in `report.md`. Not deployed.

**After the persons** (Jules, 2026-12-24): the 62 subject pages rated substantial (`tools/subjects-62.txt`), in batches, commit and push after each, no deploy; then stop and wait for Jules's review. Rework only these pages; pages that link to them may be corrected as before. The rest of the subjects and the other sections wait.

## How a batch of person pages goes

The page writing stays in the main conversation; agents (Opus) prepare and check. The tools and the briefs are in `tools/`; drafts, inbound files and frozen copies go in `work/`, one folder per batch, which stays out of the commits. `tools/place.sh` runs the three tools on a draft, `tools/rep.py` changes a draft, `tools/changed.py` lists the sentences changed since the frozen copy.

1. `tools/inbound.py` writes for each person every passage on the site that leans on the page.
2. Researchers, about three persons each, write `submissions/<name>-tov-notes.md` (`tools/briefs.md`, 1). The facts of the older pages were not checked before, so every statement kept is checked at a source.
3. Write a draft per page and put it in place with `tools/rework.py` (it holds the format of a draft). Then `tools/letters.py`, `tools/check.py`, and see that each page loads on the dev server.
4. Correct the errors the notes found on linking subject and person pages. Errors in posts, seed, ring and vocabulary pages go into `report.md` § Points for Jules; those texts are not changed.
5. Freeze a copy of the pages. Two reviewers and two researchers, six pages each, check voice and sources (`tools/briefs.md`, 2 and 3).
6. Apply the findings, and have the changed sentences checked again by the same agents (4). Apply, and read the changed paragraphs once more.
7. Check the inbound points again on the finished pages. Then consistency with the whole site (Jules, 2026-12-24): search `docs/` for the name and the reworked ideas, linked or not, and bring every page that tells the same fact, term, date or credit into line with the reworked page (posts, seed, ring, vocabulary and reality texts: report only).
8. Take the finished names out of `tools/older-persons.txt`, bring *Now* and *Next* above up to date, add the points to the report, commit everything pending and push to both remotes. Unreviewed pages of a next batch are left out.

Open points on pages still to come: `submissions/older-persons-open-points.md`.

## Order

1. **Persons** (378 files): the 160 rebuilt on 2026-12-23 are done, now the older ones. Two groups: thinkers (they argued) and scientists (they found).
2. **Subjects** (277): standalone subjects, pages within a subject, technical pages, landing pages last. Model pages to be chosen per kind.
3. **Rings** (about 32).
4. **Seed** (12), then **Reality** (10).
5. **Language, Vocabulary, Tools** (about 25).
6. **Real life** (15). First its guidance: `tone-of-voice/real-life-section.md` is out of date.
7. **Engineering** (57).
8. **Blog** (78 posts): report only.

## How a section goes

1. Check that the guidance is current; settle what is not.
2. Agree one model page per kind.
3. Review by the reviewer agent, about eight pages each, voice and form only, compared with the model page and with the older version of the page (for the rebuilt pages, `git show 1f16c096:<path>`). Per page: keep, light or rewrite; the reasons with a quotation; ideas and terms lost. Verdicts go into the report.
4. Compare with the findings of `submissions/site-review-2026-12-24.md` on the same pages; nothing is put to Jules twice.
5. Before a page is reworked: read every passage that links to it, in full, and list what each expects to find; check the list again afterwards.
6. Rework one page as a sample for Jules. Then the rest, always against the model page, never against the batch before. The checked facts, references and critics stay. Research notes: in `submissions/`, the removed ones in git at f8b77218.
7. Second review by the reviewer agent; a source check, separately, of every statement that is new or came back from the older version.
8. Apply the findings, then check what was added or changed in doing so, in the same two ways (`process/page-done.md` step 4b). Only then is the page shown to Jules.
9. Commit on Jules's word.

Persons and subjects: Claude reworks. Rings, seed, reality: wording that interprets goes to Jules one point at a time. Blog: Jules's voice, reported only.

**Afterwards, a job of its own (Jules, 2026-12-24):** compact the person summaries, all together, from the limit of 100 words towards the target of 50.

**Deploy:** the pages rebuilt on 2026-12-23 are on `main` and not live. No deploy from `main` before their rework is done, unless Jules decides otherwise.
