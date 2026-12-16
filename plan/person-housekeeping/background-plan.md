# Person and subject upkeep in the background: plan

Decided 2026-12-15 (Jules): as much of the upkeep as possible runs in the background, and every piece of work is cold reviewed before it comes to Jules. Commits stay on his word. The rules are `process/working-rules.md` § Delegated editing and `process/person-housekeeping.md`; this file is the execution plan and goes when the work is done.

## How every piece runs

1. **Worker agent**, in the background, in its own git worktree (`isolation: "worktree"`), so pieces running at the same time do not touch each other's files. One kind of fix per piece and one thing to do per agent (Jules, 2026-12-16), about 30 pages at most; a new kind starts with a pilot of about 10 pages.
2. **The worker's brief** carries the delegated editing rules in full: cut and replace, don't reword; reliance checked before any cut, by wording and by idea (grep the site, posts included); quotes stay quotes, exact stays exact; new sentences only from a source opened in the piece, marked in the worker's report. The worker does not edit pages outside its slice; ripple it finds goes into its report.
3. **Cold review** by the reviewer agent on the worker's diff, without the worker's reasoning (`.claude/agents/reviewer.md`). Agreed fixes go back to the worker or are applied in the main conversation.
4. **Report to Jules**: what changed, what the review caught, what needs his call. Merge of the worktree and commit on his word.
5. **Ripple** collected across pieces and applied in the main conversation, one pass per day, so two pieces never edit the same inbound page.

Pages under an active person round (track B) are left out of the sweeps (track A) until that round is committed.

## Track A: sweeps across pages (from `submissions/site-review-2026-11-23.md`)

In this order; each slice leaves this list when committed.

2. **Unlinked first mentions**: first run done (58 pages); one last, narrowed run left, about 100–120 of the 267 names found on 158 further pages; then stop, the rest goes with the person rounds. **The test:** take the name out of the sentence; if a claim about that person's idea, work or act goes missing, and the target page carries it, link; if only a label, date, credit or circumstance goes, leave it. Start with the roughly 25 where See also lists the person. Leave: hub entry lines, eponyms and compounds, period and range markers, lists of three or more names sharing one verb, biography circumstance, translator and editor credits, Key works and references, quotations, headings, bold lead-ins. The first suitable mention carries the link; if See also then repeats it, that entry goes. Traps: Burke, Skinner, Carroll, Hofstadter, Schelling, Schiller, Lorenz, Deutsch, Wallace, Wheeler, Wilson, White, Watson, Clark, Cohen, Levin, Anderson, Harman, Everett, Fisher, Huxley, Haldane, Maxwell, Hull.
3. **Labels and front matter**: the misleading label (Hutchinson→Wiener), descriptions that are dash-fragment lists (~100) rewritten as one sentence from the page's own content, title date formats, index labels.
4. **Simple fixes** from the review (typos, repetitions, broken parenthesis, trailing slash).
5. **See also clean-up**, two separate sweeps, against `tone-of-voice/positioning-section.md` § See also; in slices of 30:
   - **5a. Repeats:** entries that repeat a link the body already has (not yet counted; seen on Arendt and Schopenhauer). Mechanical; after the link sweeps 1 and 2, which add body links.
   - **5b. Unsupported:** entries the body does not support (~120 pages). Judgement per entry.
6. **Closers** (~170 person, ~10 subject): keep only named pressers or the thinker's own tension; facts into the body; cut the rest after the reliance check; a closer something relies on is re-backed from the body in checked words or flagged. Pilot first.
7. **SPLectrum vocabulary on neutral pages**: the review's list plus a search with the SPLectrum Glossary terms; replaced only with the field's or the thinker's own words from a source, else cut.
8. **Detail and one home per story**: the review's unnecessary-detail targets and the same-story groups (units of selection, evolutionary psychology, measurement problem and many-worlds, Mendelian–biometrician). The worker proposes the one home per story in its report before cutting elsewhere.
9. **Leads selected by SPLectrum's use** (Reichenbach, Spinoza, Zhuangzi, Penrose, Renouvier, Leibniz, Nietzsche, Ostrom, Sartre): research, then the rebuilt lead written out in the report; applied only after Jules has seen it (`process/person-housekeeping.md`, lead rebuilds shown first).
10. **Internal contradictions** (Kierkegaard, Collingwood, Cassirer, Anderson, Empedocles/Democritus, Landauer/Maxwell/Bennett against the thermodynamics subject): research-backed fix per page.

## Track B: person rounds (from `plan/person-housekeeping/queue.md`)

The full round per person (research, edit, cold review, report), run in the background, up to two persons at a time when they share no story. Next in the queue: Gadamer, Hegel, Descartes, Dewey, Russell, Putnam, Saussure; Benjamin within the Benjamin work. Open items on the eleven done persons stay in the queue; their source fetches are Jules's.

## Stays with Jules

Sources only he can fetch; lead rebuilds before they go on a page; who earns a page; post flags; merges and commits.

## Learned from the first two pieces (2026-12-16)

One piece at a time for now (Jules).

- **The link sweep** (pilot and full run) kept to its brief; the review found one lost reference and one missed case. A link that looks like a pointer can also back a word beside it: keep the reference on that word.
- **The Kant round** worked, with steering. What to put in the next person brief from the start:
  - a length: about the present length of the page; detail and summary decided per entry, by use on the site and importance to SPLectrum, already in the research note;
  - the importance check before the edit, not after the review;
  - nothing cut as unused on a wording search alone: search by idea (the organisms sentence and "duty" were cut and had to come back);
  - lines on other pages that now contradict the edited page are corrected in the same round, from the note.
- The research note is committed only when the researcher has reported.
