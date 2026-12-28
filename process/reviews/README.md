# Review templates

Standard reviews of parts of the site, one template per part. A template is a set of instructions that is used again and again: the frame, the phases, the brief the reviewer agents receive, and the shape of the briefing that comes back to Jules. It is tuned after each use, like any rule (`process/organic-ecosystem.md`).

These reviews look at a whole part of the site: what it holds, what the rest of the site asks of it, where it falls short. A single page done is reviewed under `process/page-done.md`. The recurring upkeep of person pages is `process/person-housekeeping.md`. A review here can feed both: it finds things, and the page work fixes them.

## The site project report

Every review takes the site project report into account (Jules, 2026-12-28): `reviews/site-project-report.md`, made with the template `site-project-report.md` in this folder. It says what the site is about, what it aims at and where it wants to go, so that pages are judged in the context of the site. Before a review starts, check whether the report is still current; its template says how.

## The full circle for one subject

Run for the first time on Life (2026-12-28):

1. **The site project report** is current (`site-project-report.md`).
2. **What the site asks** of the subject: one reader, from the site's own pages, without seeing the subject.
3. **The pages held against it**: a second reader, with `persons-and-subjects.md`.
4. **Jules decides** what goes, what moves and how the subject is ordered.
5. **The rework**, in the main conversation, with the links in both directions.
6. **A reading of the changes** by another reader, and its corrections (`process/page-done.md`).
7. **New scores**, blind, with `persons-and-subjects-quality.md`, and the table updated.
8. **The templates** get what the run taught (tuning logs). Then commit, on Jules's word.

## Earlier reviews

The results of reviews live in `reviews/`, the most recent one of each kind (Jules, 2026-12-28); `reviews/README.md` says what each holds. A review takes them as supporting information: what was already found is not found again, and what was decided stands. Each template names the pieces it uses.

## The templates

| Part of the site | Template | State |
|---|---|---|
| The site as a project: content, aims, ambitions (a report, not a review) | `site-project-report.md` | first run 2026-12-28 |
| Persons and subjects: what the site needs from the layer | `persons-and-subjects.md` | pilot, 2026-12-27: tested on the evolution strand, tuned |
| Persons and subjects: quality of each page, scored per aspect | `persons-and-subjects-quality.md` | pilot, 2026-12-27: calibration |
| The collection of subjects: which stand alone, which are a subsection, which are displayed | `collection-of-subjects.md` | first run 2026-12-28 |
| Seed and reality (SPLectrum's own voice) | — | planned |
| Rings: seed ring, close affinity, wider landscape | — | planned |
| Top row and Real Life (home, About, HAICC, P2P, the 101) | — | planned |
| Bottom row (Language, Vocabulary, Tools) | — | planned |
| Posts | — | planned |
| Engineering | — | planned |
| Rules and repo (`process/`, `tone-of-voice/`, guides, agents) | — | planned |

## What every template holds

1. **Frame.** What the part is for, what it is judged against, and what is out of scope. Taken from the tone-of-voice and section rules, and from Jules's instructions when the template was set up, with the date.
2. **Phases.** Usually these:
   - **Exploration by script.** Link maps, counts, mechanical checks. Cheap, done in the main conversation, and run before any agent.
   - **Context.** The site project report gives the picture of the site. Where the review needs more, one reader maps what the rest of the site asks of this part. That read is shared with every later reader, so no one reads it twice.
   - **Slices.** The part is divided into slices of about 40–50k words. Slices are grouped by strand or theme rather than by alphabet, so that a slice shows whether its pages hold together.
   - **Synthesis.** Done in the main conversation.
3. **The brief.** The text the reviewer agents receive, with placeholders for the context and the slice.
4. **The briefing.** The shape of what comes back. It is written for Jules to read in a few minutes, as a story first and with the detail last. It always ends with the three things that matter most and notes on the brief.
5. **After the review.** Where the findings go:
   - questions for Jules, one at a time;
   - consistency work Claude applies, saying what was done;
   - a research round (`.claude/agents/researcher.md`);
   - the person-housekeeping queue;
   - `scheduled-tasks.md`.
6. **Tuning log.** What each use taught, dated, and what changed in the template because of it.

## How a review runs

- Reviewer agents: `.claude/agents/reviewer.md` (Fable, read-only). The template's brief replaces the agent's generic output format for that task.
- **Pilot, then scale.** Run the context phase and one slice first. Read the briefing with Jules, tune the template, and only then run the rest (`process/working-rules.md` § Delegated editing).
- The synthesis is a note in `reviews/`, and replaces the last one of its kind. Nothing is committed without Jules's word.
- Scripts a template uses live next to it in this folder. They run from the repo root and write to a scratch directory, never into the repo.
