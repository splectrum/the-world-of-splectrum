# Blog Posting Guide

## Setup

- Site: splectrum.world (Cloudflare Pages, built from docs/ and deployed from local)
- Blog: splectrum.world/blog/ (Jekyll posts in docs/_posts/)
- Reference library: splectrum.world/ (Jekyll pages in docs/)
- Theme: minima with custom head.html, header.html, footer.html, post.html, home.html

## Publishing

Posts live in `docs/_posts/` as Jekyll markdown with front matter. Future-dated posts are left out of the production build until their date arrives. Nothing publishes on its own: a post goes live only when the site is rebuilt and deployed, so deploy on the post's publication day.

Publishing is done from local with `./publish.sh` at the repository root:

- `./publish.sh check` — production build into `publish/` and the checks (published posts built, future posts held back, canonical hosts, size limits); nothing is uploaded.
- `./publish.sh preview` — the same, then serves `publish/` on http://localhost:5000 with Cloudflare's local emulation.
- `./publish.sh deploy` — the same, asks for confirmation (in a non-interactive shell, including `!` commands in Claude Code, the prompt cannot be answered and the script stops silently: use `./publish.sh deploy --yes`), deploys to Cloudflare Pages (project `splectrum`), then smoke-tests the live site, including any post dated today.

The working tree must be committed first (`--allow-dirty` overrides). Dates are compared in UTC, as the build runs in UTC. Pushing to the Codeberg remote is for archiving only and is done intermittently; it does not publish.

## Cadence

Blog cadence is roughly every four days, on fixed day numbers: eight per month, between the 1st and the 28th. Posts are rescheduled as needed so the storyline makes sense.

- **The day-number grid.** The eight days are **1, 4, 8, 12, 16, 20, 24, 28**, the same every month. They form two interleaved tracks, **A — 1, 8, 16, 24** and **B — 4, 12, 20, 28**; a series can run down one track while the other carries the interleave. When scheduling or rescheduling, place posts on grid days.
- **Parking.** Posts not yet scheduled are parked on fictitious 2030 dates, grouped in series blocks, and brought back when ready. On unparking: rename the file to the real date, set the frontmatter `date:` to match (it overrides the filename), and re-point any internal cross-links to the post's new URL.
- Publication date: the post's `date:` (UTC); it goes live with the first deploy on or after that date.
- The live schedule is the `date:` of the posts in `docs/_posts/`. It is not tracked in `scheduled-tasks.md`, and scheduling is Jules's call (`process/drafted-posts.md`).
- Main and topnav update as the work evolves, not on a cadence.

## Markdown Format

Jekyll front matter:

```yaml
---
layout: post
title: "Post Title"
date: YYYY-MM-DD
labels: [category, series]
description: "One-sentence description for SEO and listings"
status: ready
words: NNN
---
```

- **description** — one sentence, used in meta tags and blog listings
- **status** — `draft` or `ready`. A post is `draft` from the moment it is written: it is then on Jules's task list for rework and review. It becomes `ready` when he has finished with it.
- **words** — body word count (target 600 average, range 300–900). Update after edits.
- **labels** — 1–2 category labels, 0–1 series label, max 3 total. What each series is for (2026-07-24):
  - **positioning** — high impact only: the load-bearing engagements where SPLectrum places itself against existing thought (e.g. Whitehead — process and anti-representationalism).
  - **conversations** — lighter meetings with thinkers and traditions: portraits, one-off engagements that accompany the main storylines without carrying them.
  - **formalisation** — formal approaches to the seed as an umbrella: category theory first, physics-of-meaning and kin later.
  - **seed** / **reality** / **creativity** / **language** — the core storylines: the principles, the metaphysics, the generative value, the language work.
  - **preamble** — posts from before SPLectrum; closed, do not add.
  - **A person post or a close-affinity page.** They are different instruments: the post is the author's voice on the person and the work; a close-affinity page is a structural resonance reading. Default to the post, which links down to the person page; a close-affinity page is earned only by a reading the hub cannot hold and that is singular to that thinker (2026-07-15).
  - A new series must earn its place — prefer an existing series or no series over minting one. The registration points are the label page, the label index, and the two hardcoded series lists (`blog-entries.html`, `post.html`).

Filename: `YYYY-MM-DD-slug.md` in `docs/_posts/`.

## Publishing Workflow

### Pipeline

```
submissions/   — raw material arrives here, uncategorised
      ↓
  conscious thought handling — analyse, discuss, decide destination
      ↓ draft-ready
drafts/        — accepted, being worked on (flat folder, category in frontmatter)
      ↓
  production   — structure, write, edit, image, links (collaborative)
      ↓
  scheduling   — compose the blog storyline (autonomous). Draft deleted.
      ↓
docs/_posts/   — published posts, date-prefixed
```

Each stage deletes on transition — git history is the archive.

**Current practice (Jules, 2026-11-23).** An idea may go through research and discussion first; at some point a draft post is written, straight into `docs/_posts/` (on a grid day, or parked on a 2030 date) with `status: draft`. From then on it is on Jules's task list for rework and review until it is `ready` (see `process/drafted-posts.md`). The repo cleanup, deleting the submission, research and groundwork notes it came from, can happen once the draft is written.

### Submission frontmatter

```yaml
---
title: Submission title
type: post-topic | series | substantial
status: new | in-progress | research | draft-ready
destinations: seed, positioning, language, reality, engineering
---
```

- **type**: `post-topic` (single post), `series` (multiple posts), `substantial` (footprint not yet defined).
- **status**: `new` (just arrived), `in-progress` (being worked through), `research` (needs outside context), `draft-ready` (ready to move to drafts/).
- **destinations**: reference library areas where the material lands. Optional.

### Conscious thought handling

Submissions are raw material that has surfaced. Before becoming a draft, each goes through:

1. **Analysis** — read the submission, understand what's in it.
2. **Discussion** — refine, split, restructure, enrich.
3. **Decision** — research/postpone, draft-ready, or rejected.

Submissions stay in `submissions/` during this process; frontmatter tracks status. A submission may be split, restructured, or absorbed. The thinking is the work — not triage, intellectual processing.

### Scheduling strategy

**Cadence.** See § Cadence: roughly every four days, on the eight fixed day numbers.

**Composition.** Alternate categories for variety, or cluster the same topic for depth. Not too many heavy core posts in a row. Engineering posts spaced out. Thinking posts as breathers. Topical bunching when posts build on each other.

**Movement.** Posts are rescheduled as needed so the storyline makes sense.

## Production — Way of Working

### Conscious thought handling

Collaborative. Submissions go through analysis, discussion, and decision before becoming drafts. The submission's frontmatter tracks status: `new → in-progress → draft-ready`.

### Draft template

The draft file is the single workspace. The post section is extractable as-is on scheduling.

```markdown
---
title: Post title
series: e.g. mycelium, language
category: e.g. engineering, philosophy
persona: e.g. SPLectrum, comment, thought
status: draft | ready
---

# Post Title
Labels: label1, label2, label3

<img src="IMAGE_URL" alt="ALT" />

[post content]

<small>This post is part of the [series name](/blog/label/series/). See also <a href="/area/page/">Page Title</a>.</small>

---
<small>Photo: <a href="https://unsplash.com/@photographer">Name</a> / Unsplash</small>

---

# Notes

## Storyline

### 1. Section
- point
- point

---

## Reference page — docs/path/to/page.md

[page content ready to copy]

---

## Vocabulary updates

- **Term** — definition

---

## Tasks on scheduling

- [ ] task
```

**Image size.** In `IMAGE_URL`, set the Unsplash URL's `w=` to `700` (twice the 350px display width). The `w=` copied from Unsplash is usually 2000–2900px: several hundred KB to over 1 MB for an image shown at 350px, against roughly 30–120 KB at `w=700`.

### Collaborative flow

1. **Scope** — discuss what the draft produces: post, reference pages, vocabulary updates
2. **Storyline** — Claude proposes storyline items (points, not prose). Jules steers, adds, corrects. Iterative until agreed
3. **Reference pages** — Claude organises reference page content in the draft, drawing from storyline and submission
4. **Narrative** — Jules writes the flowing text from the storyline
5. **Improve** — Claude improves on the narrative
6. **Edit cycles** — collaborative until ready
7. **Production tasks** — image selection, links, final review

### On scheduling

The draft produces its outputs and is then deleted:

1. Create/update reference pages in `docs/`
2. Update the relevant vocabulary page under `docs/vocabulary/`
3. Update reference library index pages
4. Ensure new pages have `lastmod` in frontmatter (today's date) — the sitemap auto-generates from it
5. Render diagrams to images if any
6. Create clean post file in `docs/_posts/` (Jekyll front matter + prose, no notes)
7. Delete draft from `drafts/`
8. Delete submission from `submissions/` (if not already deleted)
9. Commit; the post goes live with the deploy on its publication day

### Link direction: blog → site only, never site → blog

**Links run one way: a blog post may link into the reference library; a reference-library page must not link into a blog post.** The blog is the moving, time-ordered layer — posts are scheduled, rescheduled, and their URLs are derived from their date. The ref lib is the stable layer. A stable page must not point into a moving one: the moment a post is rescheduled its URL changes and the link breaks, and a link to a future-dated post is dead on the live site until the post publishes. Both failures are structural, not accidental — so the rule removes the whole class.

- **From a blog post:** link out to the ref lib freely for depth — the post tells the story, the library holds the reference. This is the encouraged direction.
- **From a ref lib page:** do **not** link into the blog. If a ref lib page wants to gesture at "the story behind this," state it as plain text without a link, or leave the connection to the reader — the blog post itself carries the link back to the library. Never a markdown link, never an include, into `/blog/…`.
- **Scope (Jules, 2026-11-23).** The rule binds the middle row — seed, reality, the resonance rings, persons, subjects, the bottom row — label pages included. The top row (home, About, Real Life, Engineering) may point to *published* posts sparingly, as further reading in the accessible telling; a page is the better target where one holds the material. A post is a dated record and a page is kept current, so even there the safe direction is post → page.
- **The old `pending-link` include is retired.** It existed only to let ref lib pages point at not-yet-published posts by emitting the link after the publish date. Under the one-way rule there is no such link to emit, so the mechanism is unnecessary. Do not add new `pending-link` includes; existing ones are being removed.

### Blog post review checklist

When reviewing existing or new posts, check:

1. **Front matter** — layout: post, title, date, labels (1–2 category, 0–1 series, max 3)
2. **Image** — no inline float styles (CSS handles sizing). Just `<img src="..." alt="..." />`
3. **Internal links** — use absolute paths (`/seed`, `/engineering/mycelium/`). No old Blogger URLs, no `jules-tenbos.github.io`, no `.html` extensions
4. **External links** — People and subjects with internal person/subject pages → use internal links. External (SEP/Wikipedia) only for names without a page. Works → Wikipedia links on person pages, not in posts
5. **Footer** — `<small>This post is part of the [series name](/blog/label/series/). See also <a href="/area/page/">Page Title</a>.</small>` "See also" followed by the target pages' titles (several joined with commas and "and"); no "More in…" or "the reference entry on…". A post without a series keeps only the See also; a post without a See also keeps only the series line. Preamble and earlier-moment posts keep their own dated line.
6. **Photo credit** — `<small>Photo: <a href="...">Name</a> / Unsplash</small>` separated by `---`
7. **No old Blogger artefacts** — no `Blogger-ID:`, no `Labels:` line (use front matter), no bold date lines in body, no `/search/label/`, no `/p/xxx.html`
8. **Voice** — consistent with the post's series and category
9. **No headings** — posts are continuous prose, no `##` section headings (those belong to reference pages)

## Tweets

Each post gets a tweet on publication, drafted when Jules asks. Tweets are not tracked in `scheduled-tasks.md`.

- **URL format — `splectrum.world/blog/YYYY/MM/slug/`. Year and month only, NEVER the day.** The permalink (`_config.yml`) is `/blog/:year/:month/:title/`. A tweet like `/blog/2026/07/08/evolution-and-brain/` is a **broken link** — the correct URL is `/blog/2026/07/evolution-and-brain/`. Get the slug from the filename (strip the date prefix), not by guessing.
- **Length — target ≤ 270 characters total, hard max 280** (text + URL + hashtags). Leave a margin; do not sail up to 280. Count the URL as its literal character length (≈40–50 chars for these), not a t.co estimate.
- **State the real character count for each option**, and if unsure, count conservatively — an option that "reads short" is not the same as one that is short. Better a genuinely tight tweet than a padded one at the limit.
- 3–4 hashtags, always including `#SPLectrum`.
- Offer 2–3 options with different angles.

## Images

- Use Unsplash URLs with size/crop parameters (e.g. `w=350&h=230&fit=crop&crop=center`)
- No inline styles — CSS handles sizing (80% centered on desktop, responsive on mobile)
- Place `<img>` tag directly in markdown — passes through to HTML

### Comment template

All comment posts use the same image and credit:

```markdown
<img src="https://images.unsplash.com/photo-1421789665209-c9b2a435e3dc?q=80&w=350&h=230&auto=format&fit=crop&crop=center" alt="Comment" />
```

Credit footer:
```markdown
---
<small>Photo: <a href="https://unsplash.com/@whale">Matthew Smith</a> / Unsplash</small>
```

## Line Breaks

- Paragraph breaks: empty line between paragraphs (standard markdown)
- Line breaks within a paragraph: use `<br>` explicitly
- Trailing two-space trick does NOT work (spaces get stripped by tooling)

## Labels

Two dimensions: **category** and **series**.

- **Category** (1–2) — the domain: philosophy, science, engineering, mathematics
- **Series** (0–1, optional) — groups posts into a journey: conversations, creativity, formalisation, language, positioning, preamble, reality, seed

Every post has at least one category. Series is added only when the post belongs to a named journey. Max 3 labels total.

### Adding a new label

Three things to update:

1. **Label page** — create `docs/blog/label/<label>.md` (copy an existing one, change the label name)
2. **Label index** — add the label to the right section (Series/Category) in `docs/blog/label/index.md`
3. **Series lists** — if the new label is a series, add it to the hardcoded series list in two places:
   - `docs/_layouts/post.html` (the `{% assign series = ... %}` line) — controls the post page header
   - `docs/_includes/blog-entries.html` (the `{% assign series = ... %}` line) — controls the blog listing

## Reference Library

The reference library lives in `docs/` and is served at `splectrum.world/`. Content roles:

- **Ref lib** — reference style. Concise, structural. No event narratives or stories.
- **Blog** — the conversation. Happenings, events, the stories behind how things evolved.
- **Documentation** — depth material, downloadable when needed (not on the live site).

Keep each surface doing its own job. If a page starts telling a story, that material belongs in a blog post — and the *blog post* links back to the ref lib page, not the other way around (see "Link direction" above). If a ref lib page needs depth beyond reference style, the depth belongs in a separate document.

### Sitemap lastmod

The sitemaps are section sitemaps, each bringing one type of content together, listed in the index `sitemap.xml` and auto-generated from frontmatter:

- `sitemap-library.xml` — the reference library: pages under `/positioning/persons/` and `/positioning/subjects/`, uses `page.lastmod`
- `sitemap-site.xml` — every other page in `site.pages` (not claimed by a section sitemap), uses `page.lastmod`
- `sitemap-blog.xml` — generated from `site.posts`, uses `post.lastmod` (falls back to `post.date`)

**Adding a section sitemap:** create `sitemap-<name>.xml` with a URL-prefix test, add the same prefixes to the `unless` in `sitemap-site.xml`, list the file in `sitemap.xml` and in the required files of `publish.sh`.

**When editing a page or post:** bump `lastmod: YYYY-MM-DD` in the frontmatter only for a substantial update: new material, a rewritten passage, a section added or removed, a changed position. Consistency sweeps across many pages leave it alone (`process/page-done.md` § Sweeps). Leave it alone for typo and wording fixes, link fixes, a sentence trimmed, or a reference added in passing. Crawlers use lastmod to prioritise re-crawl, so a date that moves on every small touch tells them nothing.

**New pages** get `lastmod` in their frontmatter on creation (today's date). No manual sitemap edits needed — the template picks them up automatically.

**Excluding a page** from the sitemap: add `sitemap: false` to its frontmatter.

### Page template

Every reference library page follows this structure:

```markdown
[Home](/) > [Area](/area/) > Page Title

# Page Title

Content...
```

- **Breadcrumb** at the top — absolute links. Root `index.md` has no breadcrumb.
- **Footer** — handled by template (footer.html). No inline footer in pages.
- **Links to blog** — **not allowed.** A ref lib page must not link into a blog post (see "Link direction: blog → site only" above). The blog is the moving layer; linking a stable page into it breaks when posts are rescheduled and dangles when they are future-dated. The blog post carries the link *to* the ref lib page; the ref lib page does not link back. If a ref lib page wants to gesture at the story, do it as plain text without a link.
- **External links** — SEP, Wikipedia for stable references.

### Linking from blog posts

- Series label link: `/blog/label/<series>` (Jekyll label page)
- Reference library link: `/<area>/` (absolute from the site root)
- Post footer pattern: see the review checklist, item 5

## Links

### Trailing slashes

All internal links must use trailing slashes. `/seed/` not `/seed`. No exceptions.

Cloudflare Pages serves everything at trailing-slash URLs. Non-slash URLs redirect (308). Google indexes the trailing-slash version and complains about the redirect. Sitemap entries, markdown links, HTML hrefs — always trailing slash.

**Corollary — file↔directory moves need no redirect.** Because every internal link carries the trailing slash, converting a page file to a directory index (`pear.md` → `pear/index.md`) keeps the same URL (`/…/pear/`). Correctly-written links keep working unchanged, so no redirect stub is required for this kind of move. Only add a redirect when a non-slash path or an external URL was shared somewhere outside the repo.

### Short URLs and moves

A page lives where its section puts it, even when that makes the URL long. Where a shorter address is useful — to share, or for a page readers look for by name — add it as a 301 redirect in `docs/_redirects` (e.g. `/start-here/` → `/real-life/spl/start-here/`). Add them sparingly: `/start-here/` is the only one kept. Internal links always use the full canonical URL, never the short one. A page that moves or is renamed gets no redirect: find and update every link to it (pages, posts, plan docs, task list) and check the built site for missing targets; the old URL drops out of the sitemap.

### Sources blocks & freshness

Reference pages (e.g. the infrastructure hub) end with a **Sources** block pointing at where the material lives upstream — `Docs`, `Repo`, `npm` — so refreshes are cheap. Do **not** add a `Snapshot:` / `verified` / `reviewed` date line to the body: freshness is tracked by the `lastmod` frontmatter, which is machine-readable and updates whenever the page is touched. A hand-written body date only duplicates `lastmod` and rots independently. Keep substantive non-date facts (e.g. "checked against bare 1.28.5") if useful, but drop the date itself.

### General
- About 5 links per post (internal + external combined) as guidance, not a limit
- Link on first mention, not every mention
- Not in the first sentence — let the reader settle in
- Every link should add value — if the reader wouldn't learn anything useful by clicking, don't link

### Internal links
- No forward links to future/scheduled posts
- Back-references to other posts: prefer series label link (`/blog/label/<series>/`) over direct post links
- Reference library links for depth — the blog points into the library
- Series/reference footer at the bottom when applicable

#### Backfill when a new person/subject page is created
Creating a page is only half the job. The figure was almost always already mentioned elsewhere — as plain text or an external Wikipedia link — and those mentions should now point inward. After adding a person/subject page:
- `grep` the whole `docs/` tree for the name (and surname variants). Convert the **first mention** on each page from plain text / external link to an internal link; leave later mentions on the same page unlinked.
- Don't forget bold-name list entries on subject pages (e.g. structuralism's "**Roland Barthes** extended…") and inline prose on *other person pages* (e.g. Kreps naming his Kafka co-creators).
- Add the new figure to See also only on pages that discuss them without linking them in the body (`tone-of-voice/positioning-section.md` § See also on person/subject pages); no reciprocal See-also links by default.
- Skip kw spans (index keyword text), `description:` frontmatter, and second mentions — those stay plain.
- Then verify: every internal link resolves to a file, and any external link used for a still-pageless figure returns 200 (drop to plain text if the Wikipedia article 404s, per the no-broken-links rule).

### External links
Three categories, all for the curious reader, woven into text, never academic:

1. **People** — first mention of a philosopher/scientist links to a biography (SEP preferred for philosophers if an entry exists, Wikipedia otherwise)
2. **Key works** — when mentioned by name, link to accessible version (arXiv, publisher, SEP)
3. **Topics/theories** — important concepts link to accessible explanation (Wikipedia, SEP)

No footnotes, no bibliography, no academic citation apparatus.
