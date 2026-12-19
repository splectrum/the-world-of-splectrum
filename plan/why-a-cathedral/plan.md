# Why a cathedral: plan

Plan, 2026-12-18. The next piece of work (Jules, 2026-12-18): back the anchors of `why-a-cathedral-1.md` with positioning work, then close affinity, reality, then the post or posts. The capture holds the content (anchors in Part I, the speculative part in Part II, the theories of meaning to check in Part III); this plan holds what has to be built and in which order.

**The anchors to support (Jules):**
1. **Terilla and Bradley's work:** meaning as continuation (the 2021 paper), concepts from the round trip (the nucleus, the 2024 *Notices* article, the 2026 types paper), entropy (the magnitude paper).
2. **Model behaviour:** models finding a solution algorithm after a brewing period (grokking and the wider pattern).

**What the site holds now (checked 2026-12-18):**
- The category theory subject (`/positioning/subjects/c/ct/`, one page) names Lambek and DisCoCat in one sentence on linguistics; nothing on the Bradley–Terilla line, formal concepts or the nucleus. The Yoneda lemma is there.
- No person page for Tai-Danae Bradley, John Terilla or Juan Luis Gastaldi. `bradley` is F. H. Bradley: a page for Tai-Danae Bradley needs its own slug.
- The Lawvere page does not mention Isbell duality (Lawvere 1986), on which the nucleus rests.
- No subject on how neural networks learn (grokking, plateaus, stages, mechanistic interpretability); no subject on compression and description length, though Kolmogorov is named on eight pages.
- The entropy subject covers Shannon entropy as one member of the family; Tsallis and magnitude are not there.
- Structuralism and semiotics have subject pages; the 2024 article's claim of "a return to a structuralist approach to language" is on neither.
- The seed page *When category theory and the seed meet* places Yoneda at P2; the capture reads it at P0, with P2 and P3 dynamic (capture, S1).

Background research already done: `submissions/category-theory-llms-research.md`, `submissions/person-candidates-research.md` (shortlist and cases), `submissions/category-theory-library-learning-research.md`, `submissions/new-ideas-need-new-languages.md`, `submissions/bradley-meaning-as-relations.md`.

---

## 1. Research notes

The research round of 2026-12-18: six notes, each cold-checked, in this folder: `research-brewing-period.md`, `research-meaning-map.md`, `research-language-piece.md`, `research-enriched.md`, `research-hott.md`, `research-rorty-vocabulary.md`; a seventh on Wittgenstein's games running (`research-wittgenstein-games.md`). What they change is in the capture's last section, "After the research round". Remaining open checks are listed in each note. Still to gather: existing teaching material (Bradley's math3ma posts, introductions to formal concept analysis) for the Tools guides, when the exercises are placed.

## 2. Positioning: subjects

**Shapes decided** (Jules, 2026-12-18): the category theory subject splits into a *What is category theory?* page (origins and core ideas) and the overview on the landing page; pages for the aspects follow (enriched category theory, higher categories, language and the rest). AI does not exist yet as a subject: it is started by this work, in three steps (Jules, 2026-12-18): the landing page on AI in general; a page on generative AI, to give it content; then the model material this work uses (language models, how neural networks learn). The doorway plan (`plan/ai/ai-meta-subject.md`) guides the landing; the full doorway grows later.

**The joint work's home** (Jules, 2026-12-18): the Bradley–Terilla–Vlassopoulos–Gastaldi work gets its full treatment in one or more subsections of the category theory subject, which takes it away from any single person. The four person pages each say their part briefly and point there.

Neutral register, the field on its own terms; no SPLectrum vocabulary.

1. **Category theory, restructured** (Jules, 2026-12-18): the subject needs restructuring to hold more aspects; hub and pieces, as the category theory strand planned (`scheduled-tasks.md`). **Central position** (Jules, 2026-12-18): category theory is the central subject, because of Yoneda, with satellite subjects branching off it for the mathematics that carries the dynamics (probability, information and entropy, learning dynamics) and its applications (language, AI). **Order of the climb** (Jules, 2026-12-18; capture S8): enriched, one level, hands-on first; then comparing two concrete categories built from data; higher levels and homotopy type theory only when there are comparisons of comparisons to organise. Homotopy type theory gets a paragraph in the higher-categories piece, not a piece of its own, for now. Pieces as discussed: the core (objects, arrows, Yoneda), **enriched category theory** (see "The enriched piece", below), higher categories, and the applied branches. The **language** piece holds: Lambek's categorial grammar (1958 a calculus of types, read category-theoretically by Lambek in 1968, pregroups 1999; `research-language-piece.md`); DisCoCat and DisCoCirc (Coecke, Sadrzadeh) as the compositional programme; the Bradley–Terilla line (texts and continuation probabilities, meaning as profile, the enriched Yoneda embedding; the nucleus and formal concepts; magnitude and entropy; types in the nucleus, 2026); the structuralist claim with Bender and Koller and Harnad as the named counter-position; where the view stands among theories of meaning, without ranking (`research-meaning-map.md`: Harris and Firth's slogan, Horwich's use theory, dynamic semantics, holism, internalist semantics). DisCoCirc's meaning updates as a neighbour of continuation. Formal concept analysis as a paragraph there, not its own subject.
   **The enriched piece** (agreed 2026-12-18): its own piece, between the core and the applied branches. Arrows that carry a value from a chosen system of values: yes or no (ordinary categories, orderings), a number in [0, 1] (Bradley's probabilities of continuation), a distance (minus the logarithm, already in Bradley–Terilla–Vlassopoulos 2021 and Pavlovic 2012; Gaubert and Vlassopoulos 2024 use it too). Lawvere's metric spaces as categories ("Metric spaces, generalized logic, and closed categories", 1973; "strong" or "V-valued" categories, "enriched" later) [C]; Kelly's *Basic Concepts of Enriched Category Theory* (1982) as the main textbook [C]; the enriched Yoneda lemma, exact, with the grading in the values on the arrows [C]; Isbell duality (Lawvere 1986: "an extremely fundamental construction in enriched category theory") and the nucleus (Pavlovic's name, 2012) [C]. The language piece explains the Bradley–Terilla line in plain terms and points here for the mathematics, so it stays readable.
2. **AI, a start** (Jules, 2026-12-18): an AI subject is needed; this work starts it, with the doorway plan in `plan/ai/ai-meta-subject.md` as its frame. First piece: **how neural networks learn** (working title): grokking, plateaus and sudden drops, stage-like learning (Saxe), induction heads, developmental stages (singular learning theory), double descent, hidden progress under a flat loss; mechanistic interpretability as the method that shows the algorithm inside (Olah, Nanda); the dispute over suddenness (measurement, Schaeffer). The field's terms are "feature" and "circuit", not "concept" or "practice" (word test from the person-candidates note). Language models themselves (next-token training, embeddings) as the piece's ground or a piece of their own.
3. **Compression and description length** (working title) — Kolmogorov complexity, Solomonoff, minimum description length (Rissanen), library learning (DreamCoder) as compression; backs the two entropies (capture S4) and gives the eight Kolmogorov mentions a home. Lower priority; only if the post leans on it.
4. **Lines on existing pages:** the entropy subject (Tsallis entropy; magnitude, a general size invariant of enriched categories (Leinster), which in the Bradley–Vigneaux case comes out as a sum of Tsallis entropies, one line); the structuralism subject (the 2024 claim of a return to structuralism, and its opponents); the Lawvere page (Isbell duality, 1986, and its later use for the nucleus). Ripple, after the subjects exist.

## 3. Positioning: persons

Jules, 2026-12-18: (nearly) all the people involved in the research deserve person pages. The cases are in `submissions/person-candidates-research.md`; the list below is the proposal, to prune with Jules.
- **The Bradley–Terilla line:** Tai-Danae Bradley (slug to distinguish from F. H. Bradley), John Terilla, Juan Luis Gastaldi, Yiannis Vlassopoulos.
- **Category theory of language:** Joachim Lambek; Bob Coecke and Mehrnoosh Sadrzadeh (DisCoCat).
- **Enriched categories and concepts:** Max Kelly (*Basic Concepts of Enriched Category Theory*, 1982; founder of the Australian school; slug `k/kelly-gm`, as `kelly` is George Kelly); Rudolf Wille (formal concept analysis); Isbell (strongest case if Isbell duality becomes a central term); Dusko Pavlovic (the nucleus; external link by default). Lawvere has a page.
- **Later:** Voevodsky, if step 3 of the climb becomes active.
- **Distributional ancestry:** Zellig Harris (case stronger after the research); J. R. Firth (in the authors' lineage through Bradley's blog; to decide).
- **Use theory:** Paul Horwich (named by the 2021 paper; to decide).
- **Model behaviour:** Chris Olah and Neel Nanda (mechanistic interpretability); Andrew Saxe (learning dynamics); Alethea Power (grokking, to decide). The brewing-period round proposes no pages; Barak, Saphra, Hoogland as external links.
- **Counter-position:** Emily Bender and Stevan Harnad.
- **Existing pages touched:** Lawvere (Isbell duality; metric spaces as enriched categories, 1973), Saussure (the structuralist return), Wittgenstein (language games, if the close-affinity piece uses them).

## 4. Close affinity

A close-affinity piece where the field resonates with SPLectrum (resonance register: the field is the section's subject, not SPLectrum; `tone-of-voice/positioning-section.md`): relational meaning as continuation, concepts as what the round trip holds, models finding algorithms. Its home to decide: a section on an existing close-affinity page (epistemology or ontology) or a page of its own; a page of its own only if it holds a reading the hub cannot (post-vs-page policy). After the subjects in section 2.

## 5. Reality

Reality is SPLectrum's content, where the seed is SPLectrum's framework (Jules, 2026-12-18). The capture's speculative part is reality material: the chain continuation → algorithm → concepts, the line → structure → line loop within and between subjects, statics drawn from the dynamics of P2 and P3, entropy with "is" as the limit (capture, Part II). Held in the is-like register, as reality pages are. Where it sits among the reality pages (epistemology, ontology, shared voice or a page of its own) to decide with Jules. Links down to the close-affinity piece and the subjects, so it comes after them.

## 6. Seed

The seed page *When category theory and the seed meet*: Yoneda at P0 as the static, P2 and P3 the dynamic and evolutionary (capture, S1). To discuss with Jules before any change; seed pages speak from the principles side only.

## 7. Posts

- **"Why a cathedral?"** — the follow-on to *The Cathedral Cavern* (formalisation series), around the anchors: Terilla and Bradley's work and the model behaviour. Written after the subjects it links down to exist. Shape and angle: Jules's.
- Further posts possible from the capture (the brewing period; "is" as the limit of "is like"; the line and the structure). Jules's call.

## Order

Jules, 2026-12-18: the category theory subject first, then the person pages, then the language section.

1. **Category theory subject:** the split (landing with the overview; *What is category theory?*), then the subsections: enriched category theory, and the category theory of language (Lambek and DisCoCat as what came before; the Bradley–Terilla line listed and explained at research level, neutral, no worked examples).
2. **Person pages:** Bradley, Terilla, Vlassopoulos, Gastaldi, each saying their part briefly and pointing to the language subsection; the rest of the candidate list (section 3) later.
3. **Language section:** the detailed discussion with examples (continuation, meaning as profile, entropy), in SPLectrum's voice, with the Tools guide to enriched categories and the Vocabulary side (concepts from the nucleus, comparing two games); links run down to Tools and the subject.
4. AI (landing, generative AI, the model material), then close affinity, reality and the post. The seed page when the discussion gets there.
