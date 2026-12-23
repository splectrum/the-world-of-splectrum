# Standards — quality rubric and SEO

Operational standards for reviewing and publishing. The quality rubric is a checking tool (after drafting, not during); the SEO standards are authoring habits.

---

## Quality rubric

### External yardstick: Google E-E-A-T and Page Quality

Google's [Search Quality Rater Guidelines](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf) give a common-sense definition of quality. E-E-A-T: Experience, Expertise, Authoritativeness, Trustworthiness (Trust at the centre). Page Quality on a 5-point scale: Lowest / Low / Medium / High / Highest.

### Purpose check: Diataxis

[Diataxis](https://diataxis.fr/) separates content by what the reader needs: Tutorial, How-to, Reference, Explanation. Most of splectrum.world is Explanation with some pure Reference. Staying in type per mode — explanation shouldn't slide into how-to; reference shouldn't carry opinion.

### Three profiles

**Ref lib (canonical):** Single narrator persona. All external and internal standards apply in full. Touchstone discipline over comprehensive. "Is like" not "is". A piece is publishable when no applicable criterion scores below 3. Below 3 on Trust or Stays-in-type is blocking.

**Topnav (lightweight):** Author voice. Confidence allowed. The check is honesty vs performance — no slogan-creep, no humble-bowing, no promotional tics. Expertise and Authoritativeness omitted; ref-lib standing-back does not apply.

**Blog (persona-grouped):**
- **Group A — SPLectrum speaks.** Full standing-back discipline. Explicit vocabulary matters.
- **Group B — Narrator speaks of others.** Restraint about applying the seed. Fidelity to subject. Learning tone.
- **Group C — Person speaks.** Most direct first person. Substance = genuine observation, not mini-manifesto.

Score each criterion 1–5 using Google PQ anchors. Comments are where the review lives — a number on its own is a signal, not a verdict.

---

### Model pages

Passages the site review of 2026-12-24 (`submissions/site-review-2026-12-24.md`) found to do what the rules ask, one or two per page type, each with what it models. Point to them when writing or reviewing a page of that type. A model stays a model only while the page stays as it is: when a listed page is reworked, check its line here in the same round.

- **Person pages.** Tajfel (`persons/t/tajfel.md`) l.14 and l.30: a person's conduct told from named sources, the objection and the answer, the biographer's own view marked as his; a dispute that outlived its subject, each finding by paper. Bowlby l.20 and l.36: a contested legacy by work and year, the critic quoted, the reply quoted, the critic last. Lakatos l.28–30 and Fitch l.20 and l.28: an exchange told in its order, each party in its own words, ending on the last word actually spoken. Wallace-D l.18–22: a contested programme claim by claim, each with its critic's own sentence and the author's own stated limit.
- **Subject pages.** The Evolution doorway: *Progress and direction* l.20–34 for a dispute over a text from both sides, each with its quotations, no ruling; *Economic change* for attribution by work and year throughout. *Category theory of language* l.38–48: a dispute in both sides' own words, the wider field placed after it. Thermodynamics, *Information and computation* l.36–42: a dispute by work and year, the conceding party quoted. Metaphilosophy, *Greece and Rome* index l.12–20: a word's history told only from its uses.
- **Posts.** 11-12 (*The Last of the Magicians*): told in Newton's and his assistant's words, every quotation backed on his page. 10-20 (*The Society That Cannot Recognise*): a dispute read as a dispute over a word, the facts agreed, no verdict. 12-01 l.24: joining and parting with a thinker stated in his own terms.
- **Rings (seed ring, close affinity).** *The turn in science* l.12: an opening that states the position and notes the rhyme in physics' own vocabulary. *Core values* l.22: a rhyme named without claiming the thinker ("Taylor sets out no triad; read across the two works, inwardness rhymes with privacy …"). *Metaphysics* l.32: one home, naming the story and pointing to the piece that tells it. *Conceptual relativity*: the field as the subject throughout.
- **SPLectrum's own pages.** `reality/shared-voice/`: the own voice at length, with no thinker walked and nothing argued against. `reality/emergence/` l.47–51: a later post carried onto a page in one paragraph. `language/what-is-a-language/splectrum/` l.61: is-like as a guard on our own writing ("Part of the fit comes free with the tool … What is not free is …").

## Linking — internal vs external

The site links internally in most sections. Positioning persons and subjects use internal links where an internal page exists, external links (Stanford Encyclopedia, Wikipedia, institutional pages) where not. The applied sections (blog, real life, engineering) have their own mix of internal and external, specified further when needed.

### The threshold test

When a name or subject enters the text, a threshold decision is made: does it live internally (has or will have its own persons/subjects page) or is it an external reference only? This decision governs whether the link points inward or outward.

- **Internal link** = the name lives on the site. A persons or subjects page exists or is being committed to.
- **External link** = the name is cited as context. No internal page exists or is planned.

Don't mention persons or subjects for the sake of it — only if important enough to warrant a persons/subjects entry or an external citation that serves the page.

### References

*References* are a positioning thing: person and subject pages, meta subjects and their pieces (Jules, 2026-12-21). Other sections (Language, Vocabulary, Tools, reality, the seed, posts) carry none; they point to the right positioning area instead. On positioning pages with a *References* section (the trial on the language meta subject, 2026-12-21; others as they are touched), a name tied to a work links to the work's entry, and the internal or external person link lives in the entry, beside the link to the work. The threshold test still decides which person link that is. The rule is in `process/page-structure.md` (References at the bottom of the page).

### Best effort and transitions

Threshold decisions are best effort at the time of writing. When a completed set of new person or subject pages is reviewed, external links to those names are replaced with internal links across the site. When a name crosses the threshold in either direction — gaining an internal page, or having one removed — the change is applied site-wide. No half-states where the same name is internal on one page and external on another.

---

## SEO standards

Every published page should be discoverable by someone who doesn't yet know SPLectrum exists. SEO is making sure the page carries enough structural signal for search engines to match it to the right query.

### Meta descriptions
- Every page and post must have a `description:` field in front matter.
- 120–155 characters. One sentence. Unique per page.
- Include the core concept the way a searcher would type it.

### Page length
- Blog posts: 300–600 words (one argument, one point).
- Reference pages: 300+ words, `##` headings to structure. Touchstone principle governs upper length.
- Landing/hub pages may start lighter and grow organically.

### Internal linking
- Link text should be descriptive, not "click here".

### Titles
- Clear and specific. Under 60 characters where possible.
- Reference pages: name the subject. Blog posts: name the insight or question.

### Images
- Every `<img>` must have an `alt` attribute describing what the image shows.

### Sitemap
- Every new page gets `lastmod` in frontmatter at creation. The sitemaps (site, library, blog) generate from it automatically.

### What not to do
- Don't write for search engines at the expense of the reader — tone-of-voice principles take precedence.
- Don't stuff keywords. Don't duplicate content across pages for SEO purposes.
