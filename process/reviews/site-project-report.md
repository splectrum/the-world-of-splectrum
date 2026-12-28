# Report template: the site project report

*State: set up 2026-12-28 (Jules). First run the same day. Tune after each run; see the log at the end.*

## Frame

What Jules set, 2026-12-28:

- **What it is.** A report on the site as a project: its content, its aims and its ambitions. It is run again from time to time.
- **What it is for.** Every review takes the report into account. The content of a page is judged in the context of the site, and this report is where that context stands. It is also the starting point for research rounds and new pages.
- **It describes and does not judge.** No findings, no gaps to fill, no recommendations: whatever it recommended, every review after it would inherit. The site itself stays the authority; each point names the pages it comes from.

**One current report**, `reviews/site-project-report.md`. A run replaces it; git keeps the earlier ones.

## What is read, in order of importance

| | Sections | Read for |
|---|---|---|
| 1 | **Blog:** the published posts, oldest first (`docs/_posts/`, `status: ready`, date not in the future) | the evolution of thinking: where it came from, what moved, where it is going |
| 2 | **Core, the static and developed part:** seed (`docs/seed/`), the rings in positioning (`docs/positioning/close-affinity/`, with `seed/` and `wider-landscape/` beside it), reality (`docs/reality/`) | what SPLectrum holds, and what it stands close to |
| 3 | **Application:** real life (`docs/real-life/`), engineering (`docs/engineering/`) | what it is used for and built into |
| 4 | **Further research, the future:** language, vocabulary, tools (`docs/language/`, `docs/vocabulary/`, `docs/tools/`) | what is opened and still to be worked out |

- The front pages (`docs/index.md`, `about.md`, `haicc.md`, `p2p.md`, `docs/positioning/index.md`) are read first, for how the site presents itself.
- Third-party software pages under engineering are documentation of other people's work: only their index pages are read.
- Persons and subjects are not read. They are the layer that is judged with this report.
- Drafts are not read (`process/drafted-posts.md`).
- Where two pages disagree, the more recent wins (`process/organic-ecosystem.md`), and the report says that they disagree.

## When it runs

By change, not by the calendar, and always on Jules's word. Before a larger review, see what changed since the commit named in the report:

```bash
git diff --stat <commit> -- docs/_posts docs/seed docs/reality docs/real-life docs/engineering docs/language docs/vocabulary docs/tools docs/positioning/close-affinity docs/positioning/seed docs/positioning/wider-landscape
```

If the core has changed, or a good number of posts have come, propose a new run.

## Phases

1. **Reading.** Three Fable readers (`.claude/agents/reviewer.md`), each with the brief below: the blog; the core; application and further research together. They return notes, not a report.
2. **Writing** (main conversation, which reads the front pages, seed and reality itself). One report from the three sets of notes, in the form below.
3. **Correction.** Jules reads and corrects. What Jules says about aims and ambitions goes into the section *From Jules*, with the date. A later run takes that section over unchanged; where the site has since moved, it says so beside it.

## The reader's brief

> You read one part of the SPLectrum site for a report on the site as a project: its content, its aims and its ambitions. Read-only; return notes inline. Repo root: the working copy of the-world-of-splectrum.
>
> Read the front pages first: `docs/index.md`, `about.md`, `haicc.md`, `p2p.md`, `docs/positioning/index.md`. Then read your part in full, in the order given: [the part, from the table, and what it is read for].
>
> **Describe, do not judge.** Say what the site says, in its own words where they carry the point, with the page after each statement. No recommendations, no gaps, no opinion on quality. SPLectrum's positions are likenesses it works with (*is like*, not *is*); report them so. Do not make the whole tidier than it is: where pages differ, say so. Do not name persons beyond what the pages themselves do.
>
> Return:
> 1. **What this part is about**, in a paragraph.
> 2. **Themes, by weight.** For each: what SPLectrum says, where (pages or posts with date), and how developed it is (stated, worked out, only touched).
> 3. **Aims and ambitions**, as stated (quote) and as shown by what the pages do. Keep the two apart.
> 4. **Movement:** what came in, what changed, what was left behind, what recent pages lean towards. For the blog this is the main part: tell it as a story with dates.
> 5. **What it leans on.** Per theme, the fields, ideas and persons from outside that the pages use or whose words they borrow, named or not.
> 6. **Open and unlike:** questions the pages leave open in so many words, and places where they disagree.
>
> At most 2,000 words.

## The report

Two to four pages, plain words.

1. **Head:** date, the commit it was made at, what was read.
2. **From Jules:** aims, ambitions and corrections in Jules's words, dated.
3. **What has changed since the last report.** Left out on a first run.
4. **The project in a page:** what the site is, what it holds, where it wants to go.
5. **The movement of thinking:** the line through the blog, and where it now leads.
6. **The themes, by weight.** Per theme: what SPLectrum says; where; how developed; and what it leans on from outside, which is what it asks of the persons and subjects.
7. **Application, and further research:** what is being built, and what is opened for later.
8. **Open:** what the site leaves open, and where pages disagree.

## How a review uses it

- The brief gives the reviewer sections 2 and 4 in full, and the themes that touch the pages under review.
- The detailed list of what the site asks of those pages is made in the review itself, starting from the themes.

## Log

- **2026-12-28, set up.** Replaces the project picture that each review made for itself (`persons-and-subjects.md`, phase 2).
- **2026-12-28, first run** (three readers, about 45,000 words each at most). The form works. Quotations in the report were checked against the pages by script; do this on every run. Give each reader a scratch file name of its own: two of them wrote to the same one.
