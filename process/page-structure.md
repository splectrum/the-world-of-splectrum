# Page structure — persons and subjects

Standard structure for positioning person and subject pages. Use these as templates when creating new pages.

§ Person page and § Subject page are the one place where it is written out what these pages hold; other files point there and do not repeat it (Jules, 2026-12-27). The voice discipline these pages follow — outside voice, no SPLectrum vocabulary or seed references anywhere on a person or subject page — lives in `tone-of-voice/positioning-section.md`, which is authoritative on voice.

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

**What a person page is for (Jules, 2026-12-24).** A short description, a short biography, then the person's main contributions to ideas, distilled. The main ideas are all there, also those SPLectrum does not use. Beyond them the page holds what another page on the site needs from it, and nothing more: no full account of the life, the work or its reception. Where a line anywhere else asks for more, this wins.

- **Each contribution stands under its usual name** (heading or bold term). The label is neutral: it names the idea and does not claim anything, also under *Criticism* ("The circularity objection", not "The proof fails."; Jules, 2026-12-27). The contribution is stated plainly: what the person found or argued, how they came to it, and what it changed. The statement comes before any example; one example is enough.
- **It reads in sentences** (Jules, 2026-12-29). Short blocks of one idea each, in which the sentences lead on from each other: what the idea is, what it answers or how the person came to it, what follows. The page reads continuously, without massive blocks of text and without mere notes. A label may be a title or the start of the sentence. The person stays in the flow of the text, and the ideas stand out. Model: [Castoriadis](/docs/positioning/persons/c/castoriadis.md).
- **Few quotations.** The idea is told in the page's own plain words; a quotation stays where its wording is what people know or look for.
- **Little of:** disputes and exchanges (only where they serve the ideas), exact sequences of events, detail in general. A limit or criticism that shapes how the idea is understood gets a sentence or two, with a link to the page that tells it.
- **A person page grows where the site uses it** (Jules, 2026-12-24). A new page starts from these guidelines only: short biography, main ideas, references. As the site grows, other pages come to depend on the person and use or highlight specific points. Those points must be well represented, here or on the subject that tells them, so the person page is updated along with the page that uses them: writing or changing a page that leans on a person includes checking that person's page. That is how it gains detail, and only where it matters for the site.
- **Say it once: the subject tells it** (Jules, 2026-12-27). Where a subject page tells an idea or a dispute, that telling replaces the one on the person page. The person page then gives the headline and a short summary, enough to know what the person found or argued, and points to the subject. What another page needs in more detail goes on the subject. Only an idea that no subject holds is told in full on the person page; when a subject takes it up, it moves there.
- **The person and their work, not the tradition.** Where the work has given rise to a tradition under the person's name (Marxism, for instance), its afterlife (schools, contested receptions, appropriations, mutations) belongs on the subject page that holds the tradition. The person page may name that subject; it does not develop it.
- **Before a page is reworked**, every passage on the site that links to it (posts, rings, reference pages) is read in full and listed with what it expects to find here; after the rework the list is checked again. Detail that another page relies on is not cut.
- **References and links matter.** Every contribution is tied to its work in *References* and linked to the subject and person pages it bears on.

Models: [Woese](/docs/positioning/persons/w/woese.md) for a scientist, [Saussure](/docs/positioning/persons/s/saussure.md) for a thinker.

### Conventions across person pages

- **Vocabulary boundary.** Terms a sister tradition already in the positioning section uses on its own (CAS's "adaptive agent" on an ecologist's page) are fine; bespoke SPLectrum vocabulary (P-tags, seed terms, retention as SPLectrum uses it) is not. Test: does the term exist independently in the tradition it comes from? Watch for clusters of individually harmless words that together carry the framework's fingerprint.
- **Co-authored work.** For work that no subject tells: one page carries the full treatment of a shared contribution, the other points to it and develops its author's distinct work (spandrels: Lewontin carries, Gould points; punctuated equilibrium: Gould carries, Eldredge points; island biogeography: MacArthur carries, Wilson points).
- **Locus pages for debates.** A debate is told on its subject page (the Mendelian–biometrician debate: integration with genetics). Until a subject holds it, one person page does (group selection: the D. S. Wilson page), and other pages link there rather than characterising it afresh.
- **Ideas first (Jules, 2026-12-23).** A person page is about the ideas. The life paragraph is short: birth, training, posts, what bears on the work, death. Misconduct cases, private life, party memberships, feuds and priority quarrels stay out unless the ideas cannot be understood without them. Critics are there for what they show about an idea: the strongest one to three, each with work and argument, and a reply only where it adds to the idea. No blow-by-blow of an exchange.
- **Contested legacy.** Voice the question substantively, the critics with their argument and the defenders with theirs; separate the contribution from the contested part; do not adjudicate. Several contested claims are each given their own reception status (the Margulis page). When a new page voices a debate an existing page doesn't reciprocate, the existing page picks up the connection.

## Subject page

**What a subject page is for (Jules, 2026-12-27).** The same scheme as a person page: a short description, a short introduction, then the main ideas of the subject. Where a line anywhere else asks for more, this wins.

- **The introduction** names the subject and says where it comes from, what it is about and who carries it. It works with or without the description.
- **Full breadth in the ideas.** All the main ideas of the subject are covered, also those SPLectrum does not use.
- **Header and summary.** Each main idea stands under its own header, its usual name, and is stated plainly before any example. Headers and bold labels are neutral, as on a person page: a name, not a claim. When there is enough under a header, it has a summary and a link to a page of its own. Otherwise the idea is treated there, inline, as a comprehensive summary: enough to know what it is about, without unnecessary detail. A subject can have both kinds side by side.
- **A dispute only where it serves the ideas**: where it shows what an idea means, what is at stake in it or where it stops. Then both sides are named, each with its argument, and no verdict is given. A quarrel that adds nothing to the ideas stays out.
- **More detail only where the site needs it.** When another page leans on the subject, the point it uses is well represented here: writing or changing a page that leans on a subject includes checking that subject.
- **Say it once.** An idea or a dispute is told here and not again on the pages of the persons, which give the headline and a short summary and point back here (§ Person page). Within a subject each idea has one page; the others point to it.
- **Persons are reached in two ways.** A name tied to a work goes through its entry in *References*; a direct link goes to the person page where the text speaks of the person rather than of one work.

It is written in outside voice, the subject on its own terms (`tone-of-voice/positioning-section.md`).

**Meta subjects.** A small number of subjects give a wide survey that SPLectrum needs, across all the fields that use the word. The list is not complete and grows naturally. Their main ideas are what each field means by it; the arrangement may follow SPLectrum, the words may not (`process/keyword-doorways.md`). A subject exists on its own or as a subsection of a meta subject, and follows this scheme either way.

**Technical subjects** (Kafka, Git, URI) follow the same scheme and are checked against the current version or specification.

1. **Front matter**: title (with abbreviation if applicable), description, layout
2. **Breadcrumb**: Home > Positioning > Subjects > Name
3. **Heading**: full name with abbreviation
4. **Description and opening** (Jules, 2026-12-26; replaces *Summary and intro* of 2026-12-22). The description only says what the subject is, in one or two full sentences. It is written with no length in mind and checked afterwards: at most 50 words. On a meta subject it also says that the page gathers what each field means by the word. Names, dates, disputes and key terms belong in the page, and the description says nothing that the page, with its pieces, does not deal with. It is stored once in front matter (`summary:`), shown under the H1 by `{% include subject-summary.html %}`, and is also the subject's index entry. **The page works with or without it:** the text that follows names the subject and introduces it by itself, never leans on the description with an *it*, *the word* or *the field*, and does not repeat it. Where the first section already does this, no opening is needed. The SEO `description` stays separate
5. **The main ideas**, as above
6. **No section that sums the page up again**
7. **References** (as pages are touched; 2026-12-21): the works the page names, in the form of *References at the bottom of the page* below
8. **See also**: the only link section at the end — no separate Persons list; persons are linked in the body where the page discusses them (Wikipedia for external, internal for persons with pages). Only pages in direct relation to what this page says, never links found by looking for neighbours, and not pages the body already links. If nothing relates directly, there is no See also. Within-positioning only — subjects and persons. No SPLectrum-side or blog links. The criteria are in `tone-of-voice/positioning-section.md` § See also on person/subject pages

Reference: [Domain-Specific Languages](/docs/positioning/subjects/d/domain-specific-languages/index.md)

### A subject with pages (Jules, 2026-12-20, revised 2026-12-27)

- **An idea moves to a page of its own by weight**, when there is enough under its header. The header, a summary of a line or two and the link stay on the first page. Never a page announced before it exists.
- **A page has a single concern** (Jules, 2026-12-27). When a page turns out to hold more than one topic, it is split, one page per topic.
- **The header links to where the idea is told.** That can also be another subject, or a person page where no subject tells it. Pointing out is preferred to repeating. Where a page of a meta subject and a subject of its own share an idea, the latter tells it; the page of the meta subject gives the headline, what the idea says about its own topic, and the link.
- **When every header links to a page**, the first page is a landing: description, introduction, then one sequence of entries, the header as a bold name with its summary. Headings to group the entries only when there are many. *References* is always a heading.
- **One sequence.** Fields and pages are not two sections: each entry has the same form, in field and facet order (the language meta subject).
- **Leaves may sit outside at first.** A name without a person page links externally until a strand needs the page (a joint decision).
- **Cross-links by aspect.** A leaf may sit under several headers, each saying what that one brings to it.

### References at the bottom of the page (Jules, 2026-12-21)

A positioning page ends with a *References* section (Positioning only: the other sections carry none and point to the positioning area instead): page-based, not a separate page, so each page stays self-contained and the scheme stays simple. References are targeted links to specific pieces of research, with links fanning out from each entry.

- **Every name tied to a work goes through its entry.** In the text, a name associated with a piece of work (a citation, a quotation, a finding, an idea that rests on a work) links to that work's entry in the same page: `[Marcus Pearce](#pearce-2018) (2018)`. The entry names the work's authors; an author with a person page on the site or a Wikipedia article carries that link on their name in the entry; the work itself is linked (DOI or open-access copy) where it can be. A strong reference to, say, an article of Rovelli's has its entry, which fans out to his person page and to the article.
- **One entry per work, several links to it.** A work by several authors has one entry, anchored on the first author (`surname-year`, lowercase); every author named in the text links to it. The entry names every author the text names, so the reader finds the name they clicked. Names inside quotations are not linked.
- **What stays outside.** A name that is only a label (an example in a list, a passing reference with no work behind it) is not routed through an entry; it may keep its person page or Wikipedia link. A pointer that sends the reader to a person page as the place a topic is told ("told under [Chomsky]") stays a direct link, like a link to another subject: it is not a citation.
- **Every page may have References**, landings included.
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
- **What a subject is** (Jules, 2026-12-28): "what is recognised externally as a subject (i.e. a unit)", not a topic: it has a name the outside world uses, and a literature of its own (linguistics, natural philosophy). It is listed when its page treats it as a whole, not only as an angle on something else.
- **Which subjects** (Jules, 2026-12-27; replaces the rule of 2026-12-22): a subject exists because the site requires it, or because Jules has approved it personally. What the site requires is made visible by the links into subjects and persons. On a review the content decides, not the links: does the site have content that this subject is about? The same question finds the missing subjects: content on the site whose subject has no page. Approved needs no such use (Ubuntu, for relational personhood). A subject inside a meta subject is listed in the A–Z as well, with its home shown.
- **Subjects** (Jules, 2026-12-22): generated, not hand-written. Each subject's entry page carries `index_name`, `field` and `summary` in its front matter (meta subjects also `meta_subject: true`); `docs/positioning/subjects/index.md` builds from them: two lines under the page title ("Meta subjects take a broad view: each looks at one subject across all the fields that use it." and "Click on the letter to expand the subjects with summaries."), then the meta subjects as one line of links labelled **Meta subjects**, then the A–Z folded by letter with a roster line (`{% include az-collapse.html %}`); the meta subjects are in the A–Z as well. What a `summary` says: § Subject page, *Description and opening*. A subject that has its place inside another one also carries `home` (the address of that subject's entry page, `"/positioning/subjects/l/language/"`), and its entry then ends with *under Language* (2026-12-28). Pieces within a subject carry no `summary` and stay off the index. A new subject exists for readers once its front matter carries these fields.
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
