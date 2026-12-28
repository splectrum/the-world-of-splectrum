# Working notes — where they live and how they are marked

## Where

- **`submissions/`** — captures of discussion and discussion findings not yet placed: an idea from the author, a capture before research. One file per piece of work.
- **`reviews/`** — the most recent review of each part of the site, supporting information for the next (`reviews/README.md`; Jules, 2026-12-28). A new run replaces the old one, also when its findings are worked off.
- **`plan/<topic>/`** — plan documents and research notes for a topic being built. One folder per topic, named in `scheduled-tasks.md`.
- **Improvement reports** from deep research (Jules, 2026-12-22) live in their topic's folder: `plan/<topic>/<subject>-coverage.md` for a built meta subject, `<subject>-scoping.md` for a planned one, the research notes behind them in `plan/<topic>/deep-research/`; the subjects audit and the missing-subjects report in `plan/subjects/`. Each report's improvement plan goes into the meta subject's own plan file, to be done. A folder sorted by origin (one run, one agent, one date) beside the topic folders is not kept (2026-12-23).
- Research notes and captures stand alone (`process/working-rules.md` § Working documents). The only linking layer is `scheduled-tasks.md`.
- **When a task is completed, everything that accompanied it is removed** (Jules, 2026-12-23): notes, research, captures, plan sections, sketches, used or not. Thoughts come wider than the output they produce; what did not make it into the output was a decision, not a loss. No archive in the repo: git is the archive. Completion of the task is the criterion, not whether the material was used. Material that still feeds open work (a queue item that rests on a note's checked wording, a review that checks pages against their notes) stays until that work is done, or its needed part moves into the open item first. Claude removes on completion as part of closing the task; when in doubt whether the task is completed or the material still feeds something, bring it to Jules for confirmation.

## Marks

Two kinds of note, two sets of marks. A note states its marks at the top, and the legend in the note is what counts.

- **Captures:** **[A]** the author's position, verbatim or near-verbatim; **[S]** an observation or suggestion from Claude, to be confirmed; **[U]** unverified, to go through a research round before it backs anything.
- **Research notes:** **[C]** checked against a source that was actually opened, with the source named (or "as quoted in" a named secondary source, when the primary was not opened); **[U]** unverified: memory, a search summary, a paraphrase that could not be opened. Never upgrade [U] to [C] without opening the source.

Captures written before 2026-11-24 use **[C]** for Claude's suggestions; their own legend says so, and they are read by it rather than rewritten.
