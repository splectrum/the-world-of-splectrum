# Page structure — persons and subjects

Standard structure for positioning person and subject pages. Use these as templates when creating new pages.

This doc covers structure only. The voice discipline these pages follow — outside voice, no SPLectrum vocabulary or seed references anywhere on a person or subject page — lives in `tone-of-voice/positioning-section.md`, which is authoritative where the two overlap.

## Person page

1. **Front matter**: title as "Firstname Lastname (born–died)", description, layout
2. **Breadcrumb**: Home > Positioning > Persons > Name
3. **Heading**: full name with dates
4. **Description, then life** (Jules, 2026-12-26; replaces *Summary, then life* of 2026-12-24). The page opens with a description that only says who this is and what they are known for: the central contribution in plain words, in one or two full sentences, without a list of their other ideas. Nationality and profession belong in it, since the page often states them nowhere else; *was* for the dead, *is* for the living. It is written with no length in mind and checked afterwards: at most 50 words. It says nothing that the page does not deal with, and key terms are explained in the page, not in the description. It is stored once, in the front matter (`summary:`), shown under the H1 by `{% include person-summary.html %}`, and is also the entry on the persons page, so it carries no links. **The page works with or without it:** the text that follows starts with the person's name and does not lean on it. Then one short biographical paragraph: external link on the name, birth, training, posts, what bears on the work, death; full sentences, no "Life" heading. It does not repeat the description.
5. **Report, don't adjudicate**, on the whole page: "argued", "developed an account of", not "established", "proved". The thinker speaks first; no seed connection, no quiet pointer, no SPLectrum vocabulary, no P-tags. Internal links to other persons and related subjects
6. **Key concepts**: bold term + explanation, one paragraph each. Outside voice — no seed references
7. **No section that sums the page up again** ("Place and influence", "Legacy" as a repeat). **Closer** (optional, "where X stops"): only when there is something worth carrying, and then only in one of the two safe modes in `tone-of-voice/positioning-section.md` (a named presser of the gap, or a tension in the thinker's own work). Never an absence stated in page voice; never the gap with SPLectrum. No P-tags, no seed vocabulary; keep it compact
8. **References** (replacing *Key works* as pages are touched; 2026-12-21): the works the page draws on, the person's own main works among them, in the form of *References at the bottom of the page* below. Until a page is converted, its *Key works* list stays: Wikipedia links, at the end before See also
9. **See also**: only pages in direct relation to what this page says, never links found by looking for neighbours, and not pages the body already links. If nothing relates directly, there is no See also. Within-positioning only — persons and subjects. No SPLectrum-side or blog links. The criteria are in `tone-of-voice/positioning-section.md` § See also on person/subject pages

**What a person page is for (Jules, 2026-12-24).** A short description, a short biography, then the person's main contributions to ideas, distilled. Where a later line on this page or in `tone-of-voice/` asks for more, this wins.

- **Each contribution stands under its usual name** (heading or bold term), and is stated plainly: what the person found or argued, how they came to it, and what it changed. The statement comes before any example; one example is enough.
- **Few quotations.** The idea is told in the page's own plain words; a quotation stays where its wording is what people know or look for.
- **Little of:** disputes and exchanges, exact sequences of events, detail in general. A limit or criticism that shapes how the idea is understood gets a sentence or two, with a link to the page that tells it.
- **A person page grows where the site uses it** (Jules, 2026-12-24). A new page starts from these guidelines only: short biography, main ideas, references. As the site grows, other pages come to depend on the person and use or highlight specific points. Those points must be well represented here, so the person page is updated along with the page that uses them. That is how it gains detail, and only where it matters for the site.
- **Before a page is reworked**, every passage on the site that links to it (posts, rings, reference pages) is read in full and listed with what it expects to find here; after the rework the list is checked again. Detail that another page relies on is not cut.
- **References and links matter.** Every contribution is tied to its work in *References* and linked to the subject and person pages it bears on.

Models: [Woese](/docs/positioning/persons/w/woese.md) for a scientist, [Saussure](/docs/positioning/persons/s/saussure.md) for a thinker.

### Conventions across person pages

- **Vocabulary boundary.** Terms a sister tradition already in the positioning section uses on its own (CAS's "adaptive agent" on an ecologist's page) are fine; bespoke SPLectrum vocabulary (P-tags, seed terms, retention as SPLectrum uses it) is not. Test: does the term exist independently in the tradition it comes from? Watch for clusters of individually harmless words that together carry the framework's fingerprint.
- **Co-authored work.** One page carries the full treatment of a shared contribution, the other points to it and develops its author's distinct work (spandrels: Lewontin carries, Gould points; punctuated equilibrium: Gould carries, Eldredge points; island biogeography: MacArthur carries, Wilson points).
- **Locus pages for debates.** Where a contested debate has a page that treats it substantively, other pages touching it link there rather than characterising it afresh (group selection: the D. S. Wilson page; the Mendelian–biometrician debate: the integration-with-genetics subject page).
- **Ideas first (Jules, 2026-12-23).** A person page is about the ideas. The life paragraph is short: birth, training, posts, what bears on the work, death. Misconduct cases, private life, party memberships, feuds and priority quarrels stay out unless the ideas cannot be understood without them. Critics are there for what they show about an idea: the strongest one to three, each with work and argument, and a reply only where it adds to the idea. No blow-by-blow of an exchange.
- **Contested legacy.** Voice the question substantively, the critics with their argument and the defenders with theirs; separate the contribution from the contested part; do not adjudicate. Several contested claims are each given their own reception status (the Margulis page). When a new page voices a debate an existing page doesn't reciprocate, the existing page picks up the connection.

## Subject page

The whole page is outside voice — the subject on its own terms, in full breadth, with no SPLectrum vocabulary or seed references anywhere. No "why this matters to SPLectrum" framing; the subject's significance is stated within its own field.

1. **Front matter**: title (with abbreviation if applicable), description, layout
2. **Breadcrumb**: Home > Positioning > Subjects > Name
3. **Heading**: full name with abbreviation
4. **Description and opening** (Jules, 2026-12-26; replaces *Summary and intro* of 2026-12-22). The description only says what the subject is, in one or two full sentences. It is written with no length in mind and checked afterwards: at most 50 words. On a meta subject it also says that the page gathers what each field means by the word. Names, dates, disputes and key terms belong in the page, and the description says nothing that the page, with its pieces, does not deal with. It is stored once in front matter (`summary:`), shown under the H1 by `{% include subject-summary.html %}`, and is also the subject's index entry. **The page works with or without it:** the text that follows names the subject and introduces it by itself (founders, origin of the word, main lines, disputes, with the links to persons and related subjects), never leans on the description with an *it*, *the word* or *the field*, and does not repeat it. Where the first section already does this, no opening is needed. The SEO `description` stays separate
5. **Origin section**: where the concept comes from — the field it belongs to, but also where the pattern resonates beyond that field
6. **Core sections**: the substance — what the concept is, how it works, key distinctions, its internal conflicts and contested receptions. Internal links to persons and other subjects where relevant
7. **Meaning section**: what makes the concept more than technical — the semantic or philosophical weight of its constructs, framed within the subject's own field
7a. **References** (as pages are touched; 2026-12-21): the works the page names, in the form of *References at the bottom of the page* below
8. **See also**: the only link section at the end — no separate Persons list; persons are linked in the body where the page discusses them (Wikipedia for external, internal for persons with pages). Only pages in direct relation to what this page says, never links found by looking for neighbours, and not pages the body already links. If nothing relates directly, there is no See also. Within-positioning only — subjects and persons. No SPLectrum-side or blog links. The criteria are in `tone-of-voice/positioning-section.md` § See also on person/subject pages

Reference: [Domain-Specific Languages](/docs/positioning/subjects/d/domain-specific-languages/index.md)

### Growing a subject: skeleton hub (2026-12-15)

For a subject that will grow over time (category theory, the AI doorway):

- **The skeleton first, and fixed.** The hub carries every branch as a headed section from the start, in its final order. Later material fills a section in; it does not reshuffle the page.
- **Short but complete in breadth.** Each section starts as a few lines in the field's voice: what the branch covers, its main names. No "coming soon", no notes about gaps.
- **A section earns its own page by weight.** When there is enough beneath it, it moves to a piece page; the hub keeps a two-line summary and the link (hub and pieces).
- **Leaves may sit outside at first.** A name without a person page links externally until a strand needs the page (a joint decision).
- **Cross-links by aspect.** A leaf may sit under several branches, each saying what that branch brings to it.

### Hub landing with pages (Jules, 2026-12-20)

When a subject is split into pages (first case: music and meaning):

- **No headings on the landing** (one exception: *References* at the bottom, which every page may have; Jules, 2026-12-21). A short opening of one or two paragraphs, which also carries the overview a closing "where it stands" section would have held, flows straight into a list.
- **The list: link plus summary.** Each entry links a page of this subject, or another subject or a person page where that already holds the topic, with a summary of a line or two. Pointing out is preferred to repeating.
- **Grouping later.** When the number of pages has grown substantially, the list may be grouped under headings; not before.
- **One sequence, no split between fields and pages** (Jules, 2026-12-20, on the language meta subject). Where a landing has field paragraphs as well as pages, they are not two sections: one sequence of entries in the same form (bold name, then the summary), each a field or a subsection, in field and facet order. Field entries are turned into subsections one by one, until the grouping is by field and facet throughout.

### References at the bottom of the page (Jules, 2026-12-21)

A positioning page ends with a *References* section (Positioning only: the other sections carry none and point to the positioning area instead): page-based, not a separate page, so each page stays self-contained and the scheme stays simple. References are targeted links to specific pieces of research, with links fanning out from each entry.

- **Every name tied to a work goes through its entry.** In the text, a name associated with a piece of work (a citation, a quotation, a finding, an idea that rests on a work) links to that work's entry in the same page: `[Marcus Pearce](#pearce-2018) (2018)`. The entry names the work's authors; an author with a person page on the site or a Wikipedia article carries that link on their name in the entry; the work itself is linked (DOI or open-access copy) where it can be. A strong reference to, say, an article of Rovelli's has its entry, which fans out to his person page and to the article.
- **One entry per work, several links to it.** A work by several authors has one entry, anchored on the first author (`surname-year`, lowercase); every author named in the text links to it. The entry names every author the text names, so the reader finds the name they clicked. Names inside quotations are not linked.
- **What stays outside.** A name that is only a label (an example in a list, a passing reference with no work behind it) is not routed through an entry; it may keep its person page or Wikipedia link. A pointer that sends the reader to a person page as the place a topic is told ("told under [Chomsky]") stays a direct link, like a link to another subject: it is not a citation.
- **Every page may have References**, landings included (their only heading).
- **Person pages too.** Person pages get *References* as well, over time, in place of a separate *Key works* list: the person's main works stand out through the way the page treats them, not through a separate heading.
- **Form.** Sorted by first author's surname; each entry: authors (lead surname first, bold), year, title (linked), venue. Links checked to resolve before they go on the page. The entry a reader jumps to is highlighted on arrival (`li:has(> span:target)` in `docs/_sass/custom.scss`).
- **Rollout.** The language meta subject first, as the trial; other subject and person pages over time (the References sweep in `scheduled-tasks.md`).
- **Detailed rules** (from the pilots on Saussure and Democritus, 2026-12-22):
  - *Own works on a person's own page:* the name in the entry is bold and unlinked (no self-link).
  - *Translations:* the anchor carries the original's year; the entry leads with the original, then the edition quoted ("tr. …, year"); the link matches the edition quoted. A DOI only for a later edition is linked with that edition named.
  - *Editors and translators* named in the text link to the work's entry.
  - *Ancient and pre-modern works:* the standard collection gets its own entry (Diels–Kranz for the Presocratics) and fragments are cited by its numbers; the translation quoted gets its own entry; later authors carrying testimony get one entry per work, cited in the text by title and passage (Bekker number, book and section), never by the edition year; the anchor carries the edition's year, the entry puts no year after the author and gives the edition year at the end. A figure with no surviving work keeps a direct link.
  - *Medieval and early-modern works* (References sweep, 2026-12-22): three cases. A named translation is quoted: the ancient-works form, the translation's edition named and linked, anchor on the edition's year. Only the original is quoted, in the page's own English: the entry names and links the text actually read (as the Corpus Thomisticum entries do), anchor on the printed edition's year; a title anchor only for an undated online text. A printed book from 1500 on always carries a year. A translation named in the text ("tr. Martineau") is named in the entry as the one quoted; where another page quotes a different translation, the entry names the passage rather than forking.
  - *Posthumously printed texts:* the anchor carries the first full printing's year and the entry says when the text was written ("Written in 1939."; "Written 1809–10; excerpts printed 1896.").
  - *Pointer or citation:* route through an entry when the text cites a specific work or passage; link the person page when it names a known idea that page tells.
  - *Repeats:* link the first mention of a work in each paragraph, and every mention that backs a quotation.
  - *Quotations:* a sweep checks a quotation where it builds that quotation's entry; an error found on the way is fixed when the source is open and checked, otherwise flagged in `plan/person-housekeeping/queue.md`.
  - *Link checks:* a DOI registered in Crossref with the right title counts as checked even when the publisher blocks automated requests (403, 202).
  - *One work, one entry text:* the same work carries the same entry text on every page; copy it from the first page that has it. The note on what was read ("Quoted from the author's copy.", "Quoted from the search text …", "Quoted as in …") belongs to the quoting, not to the work: it goes only on a page that quotes the work, and is left off where the page cites the work without quoting it (Jules, 2026-12-23).
  - *Key works on person pages:* the list goes; each work in it is discussed in the body and linked from there, or gets a sentence placing it, or is dropped if it carries nothing for the page. A placing sentence says no more than the page, the title or the list's own annotation carried, and sits at the end of a paragraph, never between a sentence and the one that points back to it, and not after the sentence that closes a life paragraph on the person's death (it goes just before it), unless it is about work published after the death. Before the list goes, each annotation is checked term by term against the body: a concept only the annotation carried moves into the body in the annotation's own words, and the page's summary on the persons index keeps its backing (learned in the References sweep, 2026-12-22, where "equipment for living", "chronotope" and "logicism" were lost that way).

## Index pages

Both persons and subjects have an A–Z index page.

- **Persons**: Surname, Firstname (born–died) link · person type, then the description, pulled from the person's own page: `{% include person-summary.html of="s/saussure" %}` inside the `kw` span. Never written on the index itself: change it in the front matter of the person page (Jules, 2026-12-24). The letter sections open on click (`_includes/az-collapse.html`)
- **Persons, name line** (Jules, 2026-12-18): under each letter heading, a paragraph marked `{: .roster}` lists the letter's persons as Firstname Lastname links, in index order, joined by `&nbsp;· `, with `&nbsp;` inside each name so no name breaks across lines. The script puts it in the letter's title line, beside the letter, so the names show while the letter is closed; the lines run to the left edge, no indent. A new person goes into the name line as well as the list.
- **Which subjects** (Jules, 2026-12-22): a subject earns its place by its value to the SPLectrum project (what it brings to the principles, the strands, the questions), as a person page does; a joint call, best effort; link counts don't settle it (Ubuntu earns its place on relational personhood however few pages link to it). A subsection or page inside a subject or meta subject is listed in the A–Z as well when it is a subject in its own right and of value to the project, with its home shown.
- **Subjects** (Jules, 2026-12-22): generated, not hand-written. Each subject's entry page carries `index_name`, `field` and `summary` in its front matter (meta subjects also `meta_subject: true`); `docs/positioning/subjects/index.md` builds from them: two lines under the page title ("Meta subjects take a broad view: each looks at one subject across all the fields that use it." and "Click on the letter to expand the subjects with summaries."), then the meta subjects as one line of links labelled **Meta subjects**, then the A–Z folded by letter with a roster line (`{% include az-collapse.html %}`); the meta subjects are in the A–Z as well. What a `summary` says: § Subject page, *Description and opening*. Pieces within a subject carry no `summary` and stay off the index. A new subject exists for readers once its front matter carries these fields.
- Entries within a letter section get `li + li` spacing (handled by CSS)
- New entries are inserted in their correct alphabetical position, not prepended. A new person or subject page does not exist for readers until it is linked from its A–Z index.

## Predecessors and provenance

When a person page's central contribution built on, generalised, or reacted to an identifiable predecessor's work, name the predecessor — even if the predecessor does not yet have their own page. The page's instinct is to start the story at the named figure; full-breadth honesty usually wants it started one step earlier. Examples: Boveri-Sutton before Morgan's chromosome proof; Wiesner before Bennett's BB84; Robertson before Price's covariance equation; Anscombe's "Modern Moral Philosophy" before Foot's virtue ethics; Mayr's population thinking before Ghiselin's species-as-individuals.

This is not a requirement to trace every intellectual lineage to its origin — touchstone over comprehensive still applies. Name the predecessor when the contribution is a proof, formalisation, development, or naming of something already in the air; omit when the contribution is genuinely novel.

## General

- Descriptions go in front matter on every page
- `lastmod` goes in front matter on creation (today's date) and is bumped only on a substantial update (`posting-guide.md` § Sitemap lastmod) — both sitemaps auto-generate from it
- Internal links preferred over external; external links (SEP, Wikipedia) on the person/subject page itself, not scattered through posts
- Key works get Wikipedia links (until a page moves to *References*)
- The page title in front matter matches the `# heading` on the page
