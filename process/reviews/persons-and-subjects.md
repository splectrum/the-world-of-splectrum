# Review template: persons and subjects

*State: pilot, set up 2026-12-27 (Jules). Tuned once, after the evolution strand (v2). Tune after each use; see the tuning log at the end. The general shape of a review template is in `README.md`.*

## Frame

What Jules set, 2026-12-27:

- **What is reviewed.** Persons and subjects (`docs/positioning/persons/`, `docs/positioning/subjects/`), as **supporting information** for the rest of the site.
- **Judged in the context of the site** (Jules, 2026-12-28). The reviewer first understands the aims and aspirations of the site, from the site project report (`reviews/site-project-report.md`), and then judges the content of the pages against them. Content that falls outside is reported item by item; Jules has it removed, or approves it as an exception.
- **One consistent knowledge base** (Jules, 2026-12-28). Subjects and persons are crosslinked, so that together they form the layer on which the site is built. Judged in both directions: what a page points to, and what points to it.
- **An independent layer.** Persons and subjects form an independent layer on which the site is built. They reference each other and external sources, and nothing else.
- **The reference mechanism is strictly followed:**
  - no link up to a SPLectrum-side page;
  - no SPLectrum vocabulary;
  - a name with a page is linked internally wherever it is linked, and a name without a page is linked externally (no half-states, `tone-of-voice/standards.md` § Linking);
  - See also follows its rules;
  - every page is listed in its index.
- **A broad approach to knowledge.** The overview carries all the headlines, including those SPLectrum does not use. Don't get stuck in details and disputes: a dispute is in only when it constitutes the subject or changes a headline (`tone-of-voice/positioning-section.md` § Headlines, not details).
- **The rest of the site is read as aspiration** (Jules, 2026-12-27). The SPLectrum side is in early evolution. What it says and leans on shows where the site wants to move to, so a need it expresses is a direction for the layer, not only a present use.
- **Expand where the site requires it.** Where the site leans on an idea, a name or a claim, the layer backs it. The review reports what is missing; it does not research or write.
- **The rules for the pages themselves** are written out in one place: `process/page-structure.md` § Person page and § Subject page (Jules, 2026-12-24/27). The review judges against them, and they win where another line differs.
- **What the review reports.**
  - **Subject gaps:** territory the site leans on that no subject holds.
  - **Dangling persons and subjects:** pages the site does not yet need.
- **What counts as site need.**
  - Counted: the blog, seed, reality and Real Life.
  - Read for the aims, not counted in the tiers: the rings (`docs/positioning/seed/`, `close-affinity/`, `wider-landscape/`). They show what the site takes from the field and where it stands close to it (Jules, 2026-12-28). In the tiers they stay a group of their own, and they are not themselves reviewed here.
  - Kept apart, not counted: engineering, the bottom row and the top row.
  - Upcoming need, not live: the drafts (`docs/_posts/` future-dated).

### Tiers

A person is supported, or dangling, by these tiers:

1. **Site.** Linked from the blog, seed, reality or Real Life.
2. **Through a subject.** Meaningfully linked in the body of a subject page that discusses them (Jules, 2026-12-27). The reviewer says which subject, and whether that subject is itself needed by the site. A name-drop does not count.
3. **Ring only**, or other surfaces only.
4. **Dangling.** Linked only from other persons, or not at all.

A subject (counted per bundle: the hub and its pieces) is dangling when no site page links to any page of the bundle. It is ring-only when only rings link to it.

"Dangling" is not a verdict. Who earns a page is decided together (`tone-of-voice/positioning-section.md` § Who earns a person page). The review gives the case: what the page holds, what could come to need it, and what weight it carries inside the layer.

## Phases

### 1. Exploration by script (main conversation)

First bring the working copy up to the live `main` (`git fetch origin main`, compare, fast-forward). A review of a stale copy reviews pages that no longer exist in that form.

```bash
python3 -I process/reviews/linkmap.py <scratch-dir>
```

The script writes:
- `linkmap.json`: per page, the inbound links counted by source group;
- `tiers.md`: the tiers;
- `crosslinks.md`: per subject, the subjects and persons it links to and whether they link back, and what links to it without an answer;
- `refchecks.md`: links leaving the layer, broken layer links, and half-state candidates.

It also writes `slugs.md`, every person slug with its title, for same-surname checks; the slice reader gets the list.

Grouping slices by strand, and the tier-2 counts, still need a reader's judgement. Assign a page to a strand by the subjects that link it in their body, not by See also.

Before a slice runs, give it the script output for its pages: half-state candidates, See also counts, and names with a page used without a link. The reader then judges the mechanics rather than gathering them.

### 2. Context: the demand map (one Fable reader)

The site project report gives the aims and the themes. For the strands under review the reader then goes to the pages the report names for those themes, and reads them in full. It returns:

1. **What the site asks of the layer**, by rough weight.
2. **A demand map by strand.** Per person or subject: what the site uses it for and where. Each is marked [page], [ext] (an external link only) or [none]. Names used without a link, and borrowed vocabulary used without a name, count as demand.
3. **Subject gaps and person gaps**, with weight: light, recurring or load-bearing.
4. **Notes on the method.**

The reader also takes what earlier reviews found for these pages:
- `reviews/layer-review-2026-12.md`: the needs and gaps already found for the strand and for the layer;
- `reviews/quality-review-2026-12/scores.md`: the rows of the pages, with the slice briefing that covers them (simple fixes and accuracy flags already raised);
- `reviews/site-review-2026-12-24.md`: for the site's own pages that lean on the strand, the findings still open (grep by page).

The report's sections *From Jules* and *The project in a page*, its themes for the strand, and the map go into every slice brief.

### 3. Slices (one Fable reader per strand)

Slices are strands of at most about 50k words. 85k took the pilot reader to the edge of its context. Group them by what the demand map shows, for example:
- the turn to language;
- phenomenology and hermeneutics;
- process and pluralism;
- physics, time and information;
- evolution;
- life and its origin;
- cognition and development;
- ethics and politics;
- philosophy's self-understanding (metaphilosophy);
- the non-Western traditions;
- the technical subjects.

Each slice gets the brief below.

### 4. Synthesis (main conversation)

Collect the slice briefings into one note in `reviews/`, in the same briefing shape for the layer as a whole. Route the findings:
- **Gaps** go to a research round, and to the keyword-doorways inventory where they are doorway material.
- **Dangling cases** go to Jules, for discussion.
- **Items outside the brief** go to Jules, who has each removed or approves it. Nothing is removed before that. An approval is noted with its date in the review note, and later briefs carry it under *What is already known*.
- **Crosslinks** to add are Claude's to apply, saying what was done. Where two subjects tell the same idea, the choice of which one keeps it is brought to Jules.
- **Reference-mechanism and register fixes** are Claude's to apply, saying what was done.
- **Person-page findings** go into the person-housekeeping queue.

## The slice brief

> You review one strand of the SPLectrum site's persons and subjects layer (`docs/positioning/persons/`, `docs/positioning/subjects/`) as **supporting information** for the rest of the site. Read-only. Return a briefing inline. Repo root: the working copy of the-world-of-splectrum.
>
> **Frame.** [The frame and the tiers above, verbatim.]
>
> **Read first:**
> - `process/page-structure.md` § Person page and § Subject page: what the pages hold, the one place it is written out (short description, short biography or introduction, the main ideas, more detail only where the site needs it, a dispute only where it serves the ideas, say it once).
> - `tone-of-voice/positioning-section.md` for voice: "What person and subject pages are for", "Full breadth", "Headlines, not details", person-page scope, "A subject page earns its place by territory", "Never fill a template slot by inference", closers, "See also on person/subject pages", "Who earns a person page".
> - `process/backing-flows-down.md`, `process/keyword-doorways.md` (meta subjects; the inventory).
> - `tone-of-voice/standards.md` § Linking.
>
> **The project.** [From the site project report: *From Jules*, *The project in a page*, and the themes for this strand. From phase 2: what the site asks of the layer.]
>
> **Your strand.** [The pages, with a path to the script's page list for the strand (lastmod, words, inbound per tier, site source files) and to `slugs.md`. A starting list of site needs from the demand map, which the reader extends and checks, and the biggest consumer pages, to be read in full. The script's mechanical output for the strand. What is already known, so it is not re-reported: the person-housekeeping queue's flags for these pages, what the earlier reviews in `reviews/` found on them and still stands, and earlier decisions.]
>
> **What to do:**
> 1. **Read the site side of the strand.** Read the source pages, and grep the posts, seed, reality and Real Life for the strand's names and ideas; a name used without a link counts. Drafts are upcoming need, kept separate. Note what the site *uses* each page or idea for.
> 2. **Judge the content in the context of the site.** Place every content item (each idea under its own header or bold label) in one of three groups:
>    - **Needed:** a page of the site leans on it, or it serves an aim or a direction of the site. Name the page or the aim.
>    - **Main idea:** the site does not use it, but it is a headline of the subject, and the wide view would be wrong without it. Say why in one line.
>    - **Outside:** neither of these.
>
>    What seems to be missing is put to the same test.
> 3. **Read every page of the strand in full.** Per page: does the overview carry the headlines, broad and current? Does it back what the site uses? Is there detail that is neither overview nor useful depth? Check register and the reference mechanism. Check **say it once** (`process/page-structure.md`): an idea or dispute is told on one page, the subject where one holds it, and the person page gives the headline and a short summary and points there. Report an idea told in full in two places, a person page that lacks the headline of an idea a subject tells about them, and a point the site leans on that neither page carries.
> 4. **Check the crosslinking.** Start from the script's `crosslinks.md`. Does the strand form one consistent whole with the other subjects and with the persons? Look for pages that speak of the same idea without a link, in both directions; for a neighbouring subject that is not named at all; for an idea told in two subjects, and which of the two should tell it; and for pages that contradict each other. Read the neighbour's page before judging. Not every link needs an answer: a link is due where the text speaks of the idea that the other page tells.
> 5. **Check the reference mechanism by grep.** Internal links resolve. Nothing leaves the layer except external sources. Look for half-states, and for names with a page mentioned without a link where a link is expected. Check See also against the rules, and the index entries.
> 6. **Subject gaps.** Territory the site leans on that no subject in the strand holds. Check `docs/positioning/subjects/` first, then the keyword-doorways inventory and `plan/` (grep), to mark each gap *planned* or *new*.
> 7. **Dangling.** Apply the tiers; for a subject, say what weight it carries inside the layer, as for persons. For each dangling page, one line: what it holds, what in the site or the drafts could come to need it, and what weight it carries inside the layer. Give the case, not a verdict.
>
> Do not research or check facts against sources. Flag what looks wrong or unbacked, and move on. Findings that are systemic by page age are reported once, as counts with two or three examples, not page by page: See also against the 2026-11-25 rule, page-voice closers on May pages, award lists.
>
> **Output: a briefing, not a findings dump.** Write it for Jules to read in five minutes and enjoy: plain, lively, concrete, the strand as a story first and detail last.
> 1. **The strand in one paragraph:** what it holds, how well it serves the site, the one thing to know.
> 2. **What the site asks of it, and whether it delivers:** a table with these columns: site need · where the site uses it · backed? (yes / partly / no) · where it should live.
> 3. **Gaps:** subject gaps first, then person gaps. Each has a weight (light / recurring / load-bearing) and is marked planned or new.
> 4. **Dangling:** in groups, one line per page, giving the layer weight and the possible future need. End each group with a one-line read of it.
> 5. **Outside the brief:** a table of the items in the third group: item · page · why it falls outside · what would be lost without it · whether another page tells it · what links to it. Above it, how many items fell in each of the three groups. Give the case, not a verdict.
> 6. **Crosslinking:** links to add and overlaps to settle, each with both pages and the idea they share.
> 7. **The layer's health in the strand:** overview breadth, detail to trim, register, reference mechanism. Only real findings, each with its file and a short exact quote.
> 8. **The three things that matter most.**
> 9. **Notes on this brief:** what helped, what got in the way, what to change.

## Tuning log

- **2026-12-27, setup and context phase.**
  - The first link script missed `<a href>` footer links, so it undercounted the pages linked from the site (102 instead of 117). The script now counts both kinds of link.
  - Name matching for half-states throws false positives (Spencer, Born, Hamilton, Morgan, Henry, Kim, Bradley, James, de Man; a page linking its own subject externally). The list is a list of candidates.
  - Seed and reality pages name almost nobody, so their need is in borrowed vocabulary. The context reader is asked to map vocabulary as well as names.
  - Jules: the rings are out of scope and are reported as a tier of their own. A person meaningfully linked from a subject counts as supported, which leaves 24 dangling persons layer-wide instead of 180.
- **2026-12-27, after the pilot: it read a stale copy.** The session's working copy stood at 2026-12-14. On `main`, all 378 person pages and most subject pages had been reworked (12-15 to 12-27), and the page rules rewritten. Most of the pilot's page findings were already fixed there. **A review starts by updating to the live `main`** (fetch and compare before phase 1), and reads only that. Two things changed in the template:
  - The richest check, "the hub says more than its persons carry", was replaced by **say it once**: under the new rule, the subject telling more than the person page is the design.
  - The page rules now come from `process/page-structure.md`.
- **2026-12-27, pilot on the evolution strand** (77 pages, 85k words, one Fable reader).
  - The format works. The site-needs table was the most useful output, and the one that took the most reading.
  - "The hub says more than its persons carry" was the richest check. It is now asked for explicitly.
  - 85k words was too much for one reader, so strands are now capped at about 50k.
  - The script now does the mechanics up front, and writes a slug–title table: the warnings in the brief missed `lorenz` (Edward), `price`, `watson`, `carroll` and `kelly`.
  - Systemic findings are reported as counts.
  - Pages are assigned to strands by body links.
  - Open, for Jules: whether a subject bundle counts as needed one hop through a site-linked meta subject. The Darwinism bundle is dangling by the rule, yet it backs the evolution hub's biology and 19 persons.
- **2026-12-28, after the cold review of the Life subject** (Jules).
  - The Life review ran on the quality template, which leaves the site side out. Its readers asked for more pages, and none of them saw that *Life and cognition* largely repeats the Cognition subject.
  - Added: content judged in the context of the site, with items outside it reported for removal or approval; crosslinking in both directions, with `crosslinks.md` from the script; the rings are read for the aims.
- **2026-12-28, Life, the first subject held against the site project report** (`reviews/life-review-2026-12.md`; two readers). What worked: the demand map made without seeing the pages, and the count of words outside per page. Proposed, not yet decided: a fourth group *told elsewhere*, since on a meta subject retelling a neighbour is the commoner finding; the question "one concern, at this size?" per page before the items; a rule for entries from other traditions, which the test for a main idea cannot settle one by one; the crosslinks script per page and not only per bundle.
