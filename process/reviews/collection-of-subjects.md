# Review template: the collection of subjects

*For the subjects taken together: which subjects there are, which stand alone and which are a subsection of a meta subject, and which are displayed on the subjects page. Set up 2026-12-28 on Jules's instruction. How review templates work: `README.md` in this folder.*

The other two templates look at the pages (`persons-and-subjects.md`: what the site needs from them; `persons-and-subjects-quality.md`: how well each is made). This one looks at the collection. It does not judge how a page is written.

## Frame

**The questions, in this order** (Jules, 2026-12-28)

1. **Which subjects should be standalone?** Those that are strong and relevant to this site as research subjects.
2. **What is the balance** of standalone against subsection that follows from it?
3. **Which subjects should be displayed** on the subjects page (`docs/positioning/subjects/index.md`)?

**Terms**

- **Meta subject**: takes a broad view of one subject across all the fields that use it. The list of meta subjects is not complete and grows naturally (Jules, 2026-12-27).
- **Standalone**: a subject with a place of its own, under no other.
- **Subsection**: a subject with its home in a meta subject, or in a larger standalone subject.
- **Piece**: a page that treats one aspect of its subject and is not a subject by itself (*The laws and the reduction*).
- A place is a matter of order first. Whether a page also moves to another address is decided later and apart.

**The two tests for standalone**

- **Strong**: a research subject in its own right. It has a name the field itself uses, a literature, principal thinkers and debates of its own. Judged on the field, not on our page: a short page can be about a strong subject.
- **Relevant**: a theme of the site project report leans on it for what it is itself, not only as a part of something wider. Judged on content, not on links: the site can be about a subject without linking to it, and a link can be made in passing (`process/page-structure.md`, *Which subjects*).

| | Relevant for itself | Relevant as part of something wider | Not relevant |
|---|---|---|---|
| **Strong** | standalone | subsection; standalone when several meta subjects need it | for Jules: approve, or let go |
| **Not strong** | subsection | piece, or told on another page | let go |

The outcome can go both ways: a standalone subject becomes a subsection, a page inside a subject becomes a subject.

**The test for display**: would a reader look for it, by this name? It is asked apart from the first two. A subsection can be displayed, with its home shown; a piece is not. Also asked: does the page as a whole give a fair picture of what the site is about, and can a reader find the way in it?

**What stands.** A subject exists because the site requires it, or because Jules has approved it personally (Ubuntu). An approved subject is not put up for letting go. Technical subjects (Avro, Kafka, Git, URI, XPath, domain-specific languages) are judged on what engineering needs. Nothing is deleted, moved or renamed on the strength of a review: it proposes.

**Out of scope:** the quality of pages, persons, and drafted posts.

## Phases

1. **Exploration by script.** `python3 -I process/reviews/subjectmap.py <out-dir>`: every listed subject and every page inside one, with size and where it is linked from.
2. **Context.** `reviews/site-project-report.md`, checked for being current. Its themes, with *Leans on*, are the measure of *relevant*.
3. **Two readers, apart from each other**, with the brief below. They see neither each other's work nor earlier lists (`plan/subjects/`), so that where they agree means something. Each gets a file name of its own.
4. **Synthesis**, in the main conversation. The two tables side by side; where they differ, the page and the report are read and both views are given. Then the earlier lists in `plan/subjects/` are compared: what they saw that the readers did not, and the other way round.
5. **Jules adds to the report** before anything is resolved (Jules, 2026-12-28).

## Brief for the readers

> You review the collection of subjects of the SPLectrum site: not how the pages are written, but which subjects there are and where each belongs. Read-only.
>
> **Read first:** `reviews/site-project-report.md` (what the site is about; its eleven themes with *Leans on* are your measure of relevance); the *Frame* of `process/reviews/collection-of-subjects.md` (terms, tests, what stands); `[MAP]` (facts per subject and page); `docs/positioning/subjects/index.md` (the subjects page).
>
> **Do not read** `plan/subjects/` or `reviews/quality-review-2026-12*`, and no other reader's work: your judgement has to be your own.
>
> **Then:** for each of the listed subjects read at least the front matter, the introduction and the headers. Read more where the place is in doubt. For the pages inside subjects, use the map and their openings, and look for those that are subjects in their own right.
>
> **Deliver**, in `[OUTPUT]`:
>
> 1. **One table with every listed subject**: subject · strong (yes / partly / no, with the reason in a few words) · relevant (for itself / as part of [what] / no; name the theme by number) · proposed place (meta / standalone / subsection of [home] / piece of [home] / for Jules) · display (yes / no) · sure or in doubt.
> 2. **Pages inside subjects that are subjects in their own right**: same columns. Only those that pass the test of strong.
> 3. **Themes of the report without a subject**: what the site is about, and no subject holds. Only what the report or the site's own pages show, each with the place that shows it. Not a wish list.
> 4. **Meta subjects**: do the present ones hold as meta subjects? Is any other subject already one in nature, or does a group of subjects ask for one?
> 5. **The subjects page** as a reader meets it: what picture of the site it gives, what is hard to find.
> 6. **The in-doubt cases**, each with the argument for both places, in two or three sentences.
> 7. **The three things that matter most**, and notes on this brief: what was unclear, what a next run should do differently.
>
> Reasons are about the subject and the site, never about the number of links alone. Say plainly where you do not know a field well enough.

## The report

One note, `reviews/subject-collection-review-YYYY-MM.md`, for Jules to read in a few minutes and to write in:

1. **The outcome in short**: a few paragraphs and the balance, now and as proposed.
2. **What changes**: only the subjects whose place or display would change, each with the reason.
3. **In doubt**: the cases for Jules, with both sides.
4. **Missing**, and **meta subjects**.
5. **The subjects page.**
6. **From Jules**: an open section for additions. A later run takes over what is still open.
7. **The full table**, last.

## After the review

- Jules adds to the report first. Then the points are taken one at a time.
- What is decided goes into `process/page-structure.md` (*Which subjects*), the inventory in `process/keyword-doorways.md`, and front matter and pages. Any page that moves gets a redirect if it has been live.
- `plan/subjects/` is brought in line, and the task list.

## Tuning log

- 2026-12-28: set up, and first run (`reviews/subject-collection-review-2026-12.md`). The two readers gave the same place on 51 of 58. What it taught, not yet taken up in the brief; Jules decides on the first two:
  - *Several meta subjects need it* has no measure, and the readers applied it unevenly: Assembly theory stands alone by it, Mineral evolution does not.
  - *Relevant for itself* when the report names persons and not their movement (Fichte, not German idealism) needs a rule. So does *strong* for the work of one thinker or one group.
  - The test for display decides nothing for the listed subjects (all 58 pass). It decides something for the pages inside subjects: ask it there.
  - Both readers missed a post that treats a subject without linking it (psychoanalysis, 09-12). "No page is about it" is said only after a search for the subject's names in the text.
  - Say whether a home may be proposed that does not exist yet, and whether `process/keyword-doorways.md` may be read (both read it, so their agreement on meta subjects is not independent).
