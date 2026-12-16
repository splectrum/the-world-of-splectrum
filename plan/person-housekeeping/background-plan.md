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
6. **Subject closers.** The person pages are done (2026-12-16); critics still to be named are on the persons' lines in the queue. Left: the 10–20 subject closers, run apart and shown to Jules before merging. Corrections that wait for Jules: `corrections-slice-8.md` and `corrections-slice-9.md`. The rules:
   - Reliance by idea: grep the person's name across docs/, posts and rings included, read each hit, and confirm the page still backs it after the cut (Darwin on inheritance was missed by wording).
   - Moved means moved: every date, name and work in cut text is placed in the body, or listed in the report with the page that carries it.
   - Grep the objection itself before cutting: where another page here names the presser (Croce, Wollheim), use that sentence.
   - The cases settled in `tone-of-voice/positioning-section.md`, "A closer is optional". A single orphan dispute moves into the page's reception entry and the heading goes.
   - Kept closers are re-read sentence by sentence for page-voice absences; moved sentences carry no orphaned question and repeat nothing on the page; minimal grammatical repairs are listed.
   - From slice 1: cut only what is itself a page-voice absence, a verdict, or an unnamed "whether … is debated"; a plain fact or a named challenger beside it stays (Aristotle, Darwin). After a cut, re-read the neighbours for what "they", "the point" or "survives" now refer to. A repair is a capital, a name for a pronoun or a dropped connective; merging sentences or putting the page's gloss inside a named critic's sentence is a reword: propose it (Bohr, Albert). When the order of a dispute changes, say what the critic's sentence was about before and after (Anderson, Kim). Another page's sentence is imported only for the same objection with the presser unnamed; where attributions differ, show both, don't swap (Boyd, Pinker). A limit "he acknowledges" without a source is flagged when cut. An absence sentence another page relies on goes into the body as it stands and is flagged for sourcing. A different objection that another page carries is left for the person round and flagged.
   - From slice 2: a thinker's reply is never deleted: it stays after a named critic, or moves into the body where the work is described, flagged if unsourced (Dahl). Never reorder sentences inside a paragraph to keep the thinker from the last word: move the paragraph whole or leave it (Castoriadis). Before removing a closer whole, go through it for the plain fact that stays (Democritus). A moved sentence carries its errors: check works, dates and co-authors against Key works (Crick). Reception moved into Life goes after the death (Deleuze). If a moved paragraph now comes before a linked name, the link moves to the first mention (Cassirer). Verdict predicates on named disputes go too ("has not been conclusively met", Carroll).
   - From slice 3: split a mixed sentence at the semicolon, the fact half stays (Einstein); a sentence stripped of its verdict must still be a sentence. A quotation in a kept or moved sentence is checked at its cited place or flagged, never carried on trust (Empedocles). A wrong factual claim is not a closer cut: leave and flag it, or report the cut as a change of meaning. Names in a parenthesis count as "moved means moved" (Gibbs, Planck). Moved sentences go where the chronology puts them (Galton). After cutting a closing "Whether…", the critic's last sentence must not stand as the page's own verdict (Foot). A closer down to one sentence joins the body and the heading goes.
   - From slice 4: a "whether … is debated" that names one side and gives the ground of the objection is a real objection by unnamed critics: keep it whole, queue the name (Henrich). An imported sentence brings its referents: what does "response" or "this" answer on the new page (Hull, Kitcher)? When a cut lead-in introduced a term, check the term's next use. Every sentence put together from a fragment is listed as a reword, with a cut-only alternative (Hanslick).
   - From slice 5: a self-stated limit ("he explicitly disclaims …") is checked at the cited work before it is cut or moved; where the source contradicts it, cut it and report it as a wrong claim (Levin on consciousness). After cutting a closing "whether", re-read the stub: if it no longer says what the limit is (Lovelock), or the page loses its only caveat on an attribution (Locke), keep it whole. Flag "no reception left" when the closer was the only one (Langer). A gloss joined to a critic's sentence takes a colon.
   - From slice 6: before importing a critic's sentence, check whom the critic aimed at; a line from another debate is not this person's presser (Lyon, "mark of the cognitive"). A reply moved into the body must make sense before the objection is raised; if not, it stays after the critic (Nussbaum). Keep the fact half of a lead-in a moved sentence needs (Morgan). If cutting a "whether" leaves a page-voice defence standing with no critical reception, keep it whole (Nietzsche). A wrong quotation seen anywhere on a slice page is checked and reported (Medawar).
   - From slice 7: a "whether" that names both sides and gives the ground stays whole, also at a paragraph's end (Putnam). When dissolving a closer leaves no critical reception, look on the subject page that holds the dispute (Sandel). An attribution corrected in the closer is grepped in the body too (Schiller). A moved sentence goes to the paragraph that introduces its subject (Quine, Davidson). Dates that contradict each other on a page are checked and reported (Price).
   - From slice 8: an outcome is a fact, not a verdict (a prediction that failed, Schumpeter). If a sentence after the cut only answers what was cut ("more predictive", "more rigorous"), the objection is real: keep both and look for the name (Sperber). When a closer goes whole, check what subject pages say of the person that only the closer backed (Sebeok). For a quotation, check whose words it is, which edition, and what it was said of (Van Beneden, Varela). A body that states as fact what the critic in its closer denies is reported (Simard).
   - From slice 9: an import is only for the same objection whose presser is unnamed on the page; another objection goes to the queue (Walker). An imported critique comes with the reply the source page holds, and a reply the person co-signed is given under their name. A sentence taken from a subject page is checked at its primary source where that is free online (Jaeger). After moving a sentence, read its neighbours for the same phrase (Zhuangzi).
   - Report per page: cut text in full, moved text with its destination, flags for the queue.
7. **SPLectrum vocabulary on neutral pages**: the review's list plus a search with the SPLectrum Glossary terms; replaced only with the field's or the thinker's own words from a source, else cut.
8. **Detail and one home per story**: the review's unnecessary-detail targets and the same-story groups (units of selection, evolutionary psychology, measurement problem and many-worlds, Mendelian–biometrician). The worker proposes the one home per story in its report before cutting elsewhere.
9. **Leads selected by SPLectrum's use** (Reichenbach, Spinoza, Zhuangzi, Penrose, Renouvier, Leibniz, Nietzsche, Ostrom, Sartre): research, then the rebuilt lead written out in the report; applied only after Jules has seen it (`process/person-housekeeping.md`, lead rebuilds shown first).
10. **Internal contradictions** (Kierkegaard, Collingwood, Cassirer, Anderson, Empedocles/Democritus, Landauer/Maxwell/Bennett against the thermodynamics subject): research-backed fix per page.

## Track B: person rounds (from `plan/person-housekeeping/queue.md`)

The full round per person (research, edit, cold review, report), run in the background, up to two persons at a time when they share no story. Next in the queue: Dewey, Russell, Putnam, Saussure; Benjamin within the Benjamin work. Open items on the eleven done persons stay in the queue; their source fetches are Jules's.

## To decide at the end

- The four persons no page links to (Kenneth Burke, Simard, Vrba, David Wheeler): link, or does each still earn a page? Simard's mother-tree claims to be checked first.
- The order of the person rounds: 178 of 319 persons have no link from a SPLectrum page, but 157 of them are linked from subject pages (Darwin 15, Lewontin 9, Plato 8, Julian Huxley 8). Proposal: own rounds for the heaviest by either count, the rest together with their subject.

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
