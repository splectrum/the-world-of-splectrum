# Person housekeeping — keeping person pages relevant

Person pages make information available to SPLectrum, so the site is self-contained (`tone-of-voice/positioning-section.md` § What person and subject pages are for). As the site evolves they need regular upkeep: the overview kept current, depth kept where it is useful, gaps filled where SPLectrum's pages lean on the person. This is the regular research update the positioning rules count on. It is recurring work, done one person at a time, not a one-off sweep. Subject pages follow the same pattern after the person pilot, in three kinds (ordinary, meta and technical subjects), with breadth in place of the person-and-work scope.

**A round of its own, or with the subject (Jules, 2026-12-16).** A person gets a round alone when SPLectrum's own pages lean on them (three links or more), when many subject pages do, or when a post needs them. Everyone else is read along when their subject has its round, so the persons of one story are checked against each other.

## The checks, per person

1. **Is the comprehensive treatment up to date?** The overview carries all the headlines of the person and their work, including the ones SPLectrum does not use, with current facts. The unused ones are summarised, one to three sentences each (`tone-of-voice/positioning-section.md` § Detail where the site uses it). The research note says for each proposed entry which page leans on it or which SPLectrum theme it matters to, or that neither applies.
2. **Where there is more detail, does it link in with SPLectrum?** Depth earns its place only where it is useful to SPLectrum. Detail that is neither overview nor useful depth (staged disputes, CV minutiae, edition apparatus, anecdote) is a candidate to cut.
3. **Do SPLectrum's references to the person need more detail here?** Where a post, ring, reality, seed or Real Life page leans on the person, the page backs it. Gaps are filled from checked sources, in the neutral register (`process/backing-flows-down.md`).
4. **What relies on the page.** List everything that points to it — posts, rings, reality, seed, subjects, the 101 — and what each uses. Material something relies on is not cut.
5. **Accuracy.** Dates and living status, birth years (sourced or absent, never inferred), attributions, and quotations checked at source or attributed to a named secondary source.
6. **One home per story.** A debate told on several pages is told once, on the page where it lives; the others point there (`process/page-structure.md` § Conventions across person pages).
7. **The link network.** Who links to the person (and whether nothing does); internal links where pages exist; labels that name their target; same-surname slugs checked; See also supported by the body and not repeating its links.
8. **Against the rules.** The tone of voice and the positioning rules: the field's voice, no SPLectrum vocabulary, no page-voice verdicts or self-narration, closer only in its safe modes, headlines not details.
9. **Index entry and front matter** match the page: label, description line (`summary:`), dates, SEO description.
10. **Does the person still earn a page?** Raised with Jules for discussion when doubtful, never decided alone (positioning-section, on who earns a person page).

## How it runs

1. **Pick the next person.** One person per round, so each page and its ripple get a real review and each round's lessons reach the next. Persons who share a story (a debate both pages tell) can be taken together as a pair or small group, raised with Jules first. Order: the persons SPLectrum leans on most first (most inbound links from posts, rings, reality and seed); persons with no inbound link come last or are raised under check 10.
2. **Research.** A research agent (`.claude/agents/researcher.md`) reads each page and everything that links to it, checks against sources, and writes a note under the checks above: what is current or wrong, what detail does not connect, which gaps SPLectrum's references open, what relies on what. Marks [C]/[U] (`process/working-notes.md`); blocked sources listed for Jules.
3. **Edit** from the note, under `process/working-rules.md` § Delegated editing: cut and replace, no rewording of claims without the source in hand, reliance checked before any cut, quotes stay quotes, exact stays exact. New material goes in from [C] findings only. `lastmod` moves when the page gains or loses substance (`posting-guide.md` § Sitemap lastmod).
4. **Cold review** of the diffs by the reviewer agent; agreed fixes applied.
5. **Report** to Jules per round: what changed, what needs his call (content, who earns a page, sources to fetch). Commit on his word. The round's research note is deleted once its work is done, in the round's commit; open items it holds for later rounds go to `scheduled-tasks.md` or the next note first.

The first round (Whitehead) was the pilot. Since 2026-12-15 (Jules's decision), as much of the upkeep as possible runs in the background through agents, each piece in its own worktree and cold reviewed before it reaches Jules; the execution plan is `plan/person-housekeeping/background-plan.md`.

## Learned from the pilot (Whitehead, 2026-11-25)

- **Quote with context.** The research note gives each quotation with the sentences around it in the source, not only its words. A passage can be verbatim and still misplaced: the pilot's "It is an example of…" referred, in the source, to a different error than the page made it define.
- **Check the Wikipedia links.** Research checks every external link on the page, Key works included; three of five were broken in the pilot. A work without an article stays plain text.
- **A lead rebuild is shown first.** (The lead is the description line in the page's front matter, `summary:`; what it says: `process/page-structure.md` § Person page.) A rebuilt lead goes to Jules written out before it goes on the page, together with the body backing it needs.

## Learned from the later rounds (Stengers, Merleau-Ponty, James, 2026-12-04/05)

- **Reliance by idea, not only by wording.** Check 4 searches the inbound pages for what they attribute to the person (single words like "ambiguity", ideas like "relations are external", slogans like "truth is what works", coinages), not only for phrases of the person page. Two rounds in a row, cuts removed ideas that seven or more sentences elsewhere leaned on; the cold review caught them. Every cut either keeps the idea in checked words or goes to the ripple list.
- **Quotes stay with their author.** A secondary source's own summary sentence is attributed to it, never presented as the person's words because it sits next to quotes it takes from them.
- **Verbatim can still mislead.** A quote cut to its convenient half, or placed so that it reads as an answer or an attack it was not, is fixed in the same round.
- **Proportion.** Rebuilt entries stay at headline length; the cold review checks the longest entry against other person pages.
- **Ripple that contradicts the edited page** (a misquote now visibly at odds with it) is fixed in the same round when it is a word or a quotation; anything larger goes to `scheduled-tasks.md`.

## Learned from the subject pilot (philosophy of science, 2026-12-16)

- **Said of what, against whom.** A quotation can be word for word right, at the right page, and still answer another question than the one our page puts it under (Popper's "break out of our framework", given as his reply to Kuhn on normal science). The research note says for each quotation what it was said of and against whom, and the edit attaches it only to that.
- **Our own summaries stay ours.** A researcher's summary, or a difference the note proposes between two thinkers, is not a finding of the field. It is attributed to someone who says it, or left out (the two cosmopolitics).
- **A rebuilt lead is checked clause by clause** against the body, and against what the site uses the page for, before it goes to Jules.
- **An abstract is not the work.** Say which of the two was read.

## Learned from the summary sweep (all persons, 2026-12-17)

What moving text around a page does wrong, found across eleven batches:

- **A moved sentence lands beside the sentence it once summed up.** The page then says it twice, contradicts itself (Everett "never returned" beside "returned indirectly"), or a pronoun points at the wrong person ("He died" after a sentence about Boltzmann). Read the new neighbours first; move only the exact words or facts the body lacks.
- **"Covered by the body" is a claim to check word by word.** A term, a name, a qualifier, an abbreviation the body goes on using, a phrase another page quotes: if the body does not carry it exactly, it moves rather than goes.
- **Verdicts travel.** A page-voice verdict from an opening ("the most influential …") does not go into the life or a section opener; cut it when nothing rides on it.
- **Links.** The link sits on the first mention that says something, with the first name; a pointer ("is treated on the X page") keeps its own link. A link moved onto a name is checked: seven SEP entries on names did not exist.
- **The description line** (`summary:`) says who the person is and what they are known for, as the page says it, and attributes nothing the page does not state. Nationality and profession may stand there alone, if they are checked.
