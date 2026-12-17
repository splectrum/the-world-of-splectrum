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

The runs with minor changes (links, See also repeats, labels) are complete (2026-12-16). What follows needs judgement and waits for Jules. Each slice leaves this list when committed.

5. **See also, what is left to judge**: the persons never mentioned on a page are out (329 entries, 2026-12-16), the gaps they showed are on the persons' lines in the queue. Left: 31 person entries, about 13 of them weak (the name only in a title, an award or an adjective), and the subject entries, which mostly read well. Low priority; can go with the person and subject rounds.
7. **SPLectrum vocabulary on neutral pages**: pilot done (2026-12-16), no full run needed. Left: pluralism, to discuss with Jules (`pluralism-wording.md`); a read of the other bundles SPLectrum sorted itself (metaphysics map, cognition doorway, domain-specific languages, epistemology) and of the older person pages the rings link to (last changed before July, about 46). What to look for is framing more than words: first and last sentences of entries, "structural claim", "none privileged", "anticipated", "best read as", a thinker made to argue the page's sorting (the fix: "What places X here is …"). The replacement is tested like the original.
8. **Detail and one home per story**: the review's unnecessary-detail targets and the same-story groups (units of selection, evolutionary psychology, measurement problem and many-worlds, Mendelian–biometrician). The worker proposes the one home per story in its report before cutting elsewhere.
9. **Summary on the persons page, life first on the person page** (Jules, 2026-12-16; `process/page-structure.md`; model: Ryle). Letter by letter, 20 to 30 pages at a time, 319 to go. Per page: the opening paragraph goes; what it says that stands nowhere else on the page, or that a post or another page leans on, moves into the text first; the first sentence of the life says who this is, and a "Life" heading above it goes; a life written in notes ("Studied at …", "Died …") is put into full sentences, every fact and date kept as it is, nothing added (Jules, 2026-12-17); a closing section that only repeats goes too; the persons page gets one or two sentences in place of the keywords, with the terms a reader would search for. lastmod stays as it is: the sweep moves text but changes no content (Jules, 2026-12-17). The summary must be true of the whole person, not of our use of them: this replaces the separate rebuild of nine openings (Reichenbach's went with the letter R; Spinoza, Zhuangzi, Penrose, Renouvier, Leibniz, Nietzsche, Ostrom and Sartre need their summary written with that in mind). Cold review per slice; the first slice, the letter R, is shown to Jules before the rest. Person rounds and subject rounds use the new form from now on.

## Track B: person rounds (from `plan/person-housekeeping/queue.md`)

The full round per person (research, edit, cold review, report), run in the background, up to two persons at a time when they share no story.

**Who gets one (Jules, 2026-12-16):** about 30 persons, not all 305 in the queue.
- The 27 with three or more links from SPLectrum's own pages (the top of the queue, down to Vygotsky): next Dewey, Russell, Putnam, Saussure.
- A few the subject pages lean on most: Darwin (15 subject pages), Lewontin (9), Plato and Julian Huxley (8 each).
- Anyone a post or a new strand needs: Benjamin is done (2026-12-16), ahead of his post.

**The rest go with their subject:** when a subject has its round, its persons are read along in one piece and checked against each other. Their flags stay in the queue until then. This needs the subject process first (`scheduled-tasks.md`).

Open items on the persons already done stay in the queue; their source fetches are Jules's.

## To decide at the end

- David Wheeler: no page links to him and the site review gives no hook for him. (Kenneth Burke, Simard and Vrba keep their pages, site review A9; their link comes with their subject.)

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
- **The Gadamer round** held its length from the start. The review caught two lines where the research note had summarised instead of quoting, and a page that quoted more than it explained. In the next brief: page references on direct quotations only, each entry says in plain words what the idea is, and a summary in the note is marked as one.
- **The Hegel round**: plain words with his own examples worked best of the three; the review still found a quotation attached to the wrong noun and two summaries that read as his statements. Keep asking the reviewer to name each sentence that loses a newcomer.
- **The Descartes round**: a trim halved a sentence and reversed its sense (ideas as the only access, without "necessarily in the things"). After a trim, re-read each shortened claim against the note.
- The research note is committed only when the researcher has reported.
