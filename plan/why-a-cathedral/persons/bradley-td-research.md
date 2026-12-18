# Tai-Danae Bradley: person research note

Research note, 2026-12-18, for a new person page at `docs/positioning/persons/b/bradley-td.md` (Jules decided on the page, 2026-12-18). A working note, not a site page. Nothing here is a decision.

Marking: **[C]** = checked against a source opened in this round, named by its key in the Sources list at the end; "[C, prior]" = checked in an earlier note of this round, named, and reused, not re-opened. **[U]** = unverified (memory, a search summary, or a source that could not be opened). "Reading:" marks my inference, not a source's claim.

Reused, not redone: `submissions/person-candidates-research.md` (her entry), `plan/why-a-cathedral/research-language-piece.md`, `research-enriched.md`, `research-meaning-map.md`, `submissions/category-theory-llms-research.md`, `submissions/bradley-meaning-as-relations.md`.

---

## 0. What the site holds (grep of `docs/`, 2026-12-18)

- **No page and no link.** The only mention is the drafted post `docs/_posts/2026-12-20-the-cathedral-cavern.md` (her name unlinked, an external link to math3ma.com, the 2021 paper on arXiv). Drafted posts are Jules's call; noted only so the page does not contradict it.
- **Collision.** `b/bradley` is F. H. Bradley, whose page is about relations (the regress, internal relations): a reader can easily confuse the two in a relational context. Every label to the new page should carry the full name. The slug `b/bradley-td` follows the initials pattern (`wilson-ds`, `morgan-cl`, `huxley-j`).
- **No co-author has a page:** Terilla, Vlassopoulos, Gastaldi, Vigneaux, Stoudenmire, Bryson. Lawvere (`/positioning/persons/l/lawvere/`), Saussure, the structuralism subject and the category theory subject (`/positioning/subjects/c/ct/`, line 44: Lambek and DisCoCat only) exist.
- **Precedent for a living person without a birth year:** title without dates ("Artemy Kolchinsky", "Melanie Mitchell", "Joseph Henrich"); index entry "Kolchinsky, Artemy" with no dates.

---

## 1. Identity and affiliations

- **Name, pronoun.** Tai-Danae Bradley, "she" [C, Q; A].
- **Birth year, nationality.** No source opened states a birth year or nationality. Do not derive one from the 2008 college entry or the 2014 degree.
- **Origin.** "I was born and raised in Richmond, VA" (her answer on the Mathematically Gifted & Black honoree page) [C, MGB]; "came to City College from Richmond, Va." [C, CCNY-G]. A personal detail: optional, see § 5.
- **Undergraduate.** Entered the City College of New York in 2008, played on the basketball team, meant to go into sports nutrition; after her calculus professor changed her mind, "She quit the basketball team and decided to double-major in math and physics" [C, Q]. BS, Mathematics and Physics [C, CCNY-G]; "She finished her undergraduate degree at CCNY in 2014" [C, CCNY-M]. Her own account names a "Calculus 3 course" after her second year [C, MGB].
- **PhD.** Doctor of Philosophy in Mathematics, CUNY Graduate Center, date of degree June 2020; advisor John Terilla; committee Scott Wilson and Thomas Tradler; dissertation "At the Interface of Algebra and Statistics" [C, AW]. 135 pages (arXiv 2004.05631) [C, A].
- **Postdoc.** "spent some time as a postdoctoral researcher at X, the Moonshot Factory (Google X)" [C, About]; UNL: doctorate in 2020, "then spent time as a postdoctoral researcher at X" [C, UNL]. Start: her About page lists a CUNY GC news item "Math3ma Blogger and Recent Alum Lands a Postdoc at Google's X" dated November 2020 [C, About]; the item itself was blocked [U on its text]. End date not found.
- **Industry, dated.** December 2021: "Tai-Danae Bradley of Alphabet Inc.'s Sandbox team", "a research mathematician at Alphabet Inc." [C, SF]. February 2024: "research mathematician at SandboxAQ and a visiting faculty member at The Master's University" [C, prior: N, author notes p. 174]. December 2024: SandboxAQ, Palo Alto, on a paper [C, prior: arXiv 2412.17772 HTML]. April 2025: "a researcher at the artificial intelligence company SandboxAQ" [C, Q]. Current on her own page (footer © 2015–2025) and on the university's profile (fetched 2026-12-18, "currently works as a research mathematician at SandboxAQ, a spinout from Alphabet, Inc.") [C, About; TMU]. Reading: Sandbox (Alphabet) and SandboxAQ are the same team before and after the spin-out; the sources do not say she moved with it, so the page should give the two dated descriptions or only "SandboxAQ".
- **The Master's University (Santa Clarita, California).** Title on the university's profile: "Executive Director of The Math3ma Institute & Visiting Research Professor of Mathematics and Computer Science" [C, TMU]. Joined in 2021: "deeply honored to join TMU faculty this year as a visiting research professor of mathematics and computer science" (her article of 30 October 2021, reprinted by the university) [C, TMU-N]. The institute's page lists her as "Co-founder, Executive director" [C, Inst]. Her own page says "visiting professor of mathematics" [C, About]; use the university's title.
- **Television and public exposition.** Co-host of PBS Digital Studios' *Infinite Series* (2017–2018) [C, About; TMU "former co-host"; CCNY-M].
- **Honour.** 2024 honoree, *Mathematically Gifted & Black* [C, MGB]. See § 5 (standing, not work).
- **No 2026 work found.** arXiv author search lists eleven items, the latest the magnitude paper (v2 24 November 2025) [C, AS]; a web search for 2026 found nothing [U, search summary]. The line's 2026 papers are by Gastaldi, Jarvis, Seiller and Terilla, without her [C, prior: research-language-piece S14, S15].

---

## 2. Works, each with its headline and what leans on it

**a. Quantum probability for statistics: the thesis and the sequence models (2019–2020).**
- [C, A 2004.05631] The thesis "takes inspiration from quantum physics to investigate mathematical structure that lies at the interface of algebra and statistics": a joint distribution modelled as a rank-one density operator; the partial trace gives reduced density operators whose eigenvectors carry information about how subsystems interact; it asks "the extent to which the eigenvectors capture 'concepts'"; sketches modelling entailment in natural language by densities; "initial inspiration for this thesis comes from formal concept analysis"; closes on free (co)completions, where "the 'fixed points' of a morphism with its adjoint encode interesting information".
- [C, A 1910.07425] With E. Miles Stoudenmire and Terilla, "Modeling Sequences with Quantum States: A Look Under the Hood" (arXiv October 2019; *Machine Learning: Science and Technology* 1, 035008, 2020): a pure entangled state models a distribution on sequences; a DMRG-based training algorithm uses the extra information in the reduced densities to build a tensor network model.
- Leans: capture A2 (concepts from the round trip): the thesis's fixed points are the seed of the later nucleus, and the *Notices* article cites the thesis as part of that programme [C, prior: category-theory-llms-research § 1.4]. **Proposal:** two to three sentences, with the fixed-points clause as the link to (c).

**b. Language as an enriched category (2020–2021).** The work the site leans on most.
- [C, A 2007.03834] With Yiannis Vlassopoulos, "Language Modeling with Reduced Densities" (arXiv July 2020; *Compositionality* 3, 2021): from the observation that language models are "built entirely from correlations in unstructured text data", the question "What mathematical structure exists in unstructured text data?", answered: "sequences of symbols from a finite alphabet ... form a category enriched over probabilities", with a functor to reduced density operators (the Loewner order as "a toy example of entailment"). Reading: the predecessor of the 2021 paper; the page should start the story here (page-structure, *Predecessors*).
- [C, A 2106.07890; P; prior: research-language-piece S8, S9] With John Terilla and Vlassopoulos, "An Enriched Category Theory of Language: From Syntax to Semantics" (arXiv June 2021, v2 November 2021 "major revision"; *La Matematica* 1(2), 2022, pp. 551–580). Objects are expressions; the hom object is the probability "that one expression is an extension of another"; this category "is syntactical — it describes what goes with what"; via the Yoneda embedding they pass to [0, 1]-valued copresheaves, which is "semantic — it is where we find meaning, logical operations such as entailment" (abstract). A text's copresheaf is "the meaning of the text, as in dynamic semantics" (p. 2) [C, prior: research-meaning-map S1].
- Their frame, in their words [C, P pp. 3–4]: the algebraic picture of language (the meaning of "red" as the ideal of expressions containing it, a space of meanings, translation as "a change of coordinates on the space of meanings", Lawvere's 1969 syntax–semantics duality) is "inspirational, but incomplete"; "What is missing is the distribution of meaningful texts."
- Predecessor credited by the paper: Lawvere. Categories enriched over [0, ∞] "are typically called generalized metric spaces [Law73, Law86]"; −ln turns the probabilities into such a space (§ 5) [C, P p. 21; prior: research-enriched S6]. The site's Lawvere page lacks the 1973 paper (research-enriched § 0), which the enriched piece will need.
- Her own account [C, M]: "we just looked at what LLMs have access to — namely, loads of strings of text — and started identifying some mathematical structure that's there" (Math3ma, 1 February 2025), after "I don't mean we proposed a model for language and tried to make the case that it's a good one, per se."
- Lineage as the authors give it: Horwich's use theory, dynamic semantics and Harris's distributional hypothesis, "consistent with", not descent; Wittgenstein not named [C, prior: research-meaning-map § 1]. In her blog she frames the copresheaf idea as formalising Firth's "company it keeps" [C, prior: research-meaning-map, cold check].
- Leans: the capture A1 and S1a, the planned enriched piece and language piece of the category theory subject, the glossary entry *Continuation* ("each step weighted by what could follow"), the drafted post. **Proposal:** the fullest entry on the page; the field placement (neighbours, counter-positions) goes on the language piece, not here.
- **Word test.** The arrow is "extends"/"extension" in their words; "continuation" appears in their abstract for what models return ("a natural language text continuation"). "Meaning" for the copresheaf is their term. On the page, use theirs ("extension"), quote "meaning", and keep "continuation" to the abstract's use: it is also a glossary term.

**c. The structure of meaning: nuclei and formal concepts (2024).** Co-authored with Juan Luis Gastaldi and Terilla, "The Structure of Meaning in Language: Parallel Narratives in Linear Algebra and Category Theory", *Notices of the AMS* 71(2), February 2024, pp. 174–185 [C, prior: N; About].
- Headline [C, prior: research-language-piece § 3]: the word-by-context matrix becomes a profunctor, the singular vectors become its nucleus; with yes/no entries the nucleus is the lattice of formal concepts; the authors argue for "a return to a structuralist approach to language" (p. 174), against Bender and Koller (p. 182).
- Word test: "formal concept" is Wille's term of art; "nucleus" is the enriched-category term (Willerton, Pavlovic); "structuralist" is the authors' word [C, prior].
- Leans: capture A2, the language piece, the structuralism subject (Option B in category-theory-llms-research). **Proposal:** two to three sentences, plus the dispute in one sentence with names on both sides, or a pointer to where the dispute lives (§ 4, open). Co-authored: the language piece (or a later Gastaldi or Terilla page) carries the full treatment; this page points.

**d. Magnitude and entropy (2021, 2025).**
- [C, A 2107.09581] "Entropy as a Topological Operad Derivation" (sole author; *Entropy* 23(9), 1195, 2021): Shannon entropy defines a derivation of the operad of topological simplices, and every such derivation is, at a point, a constant multiple of Shannon entropy; it relies on Faddeev's 1956 characterisation and Leinster's variation. A companion for a lay audience, "A New Perspective of Entropy", *Journal of the Math3ma Institute* 1(1), pp. 35–65 [C, About].
- [C, A 2501.06662; prior: research-language-piece S12, S13] With Juan Pablo Vigneaux, "The magnitude of categories of texts enriched by language models" (*Theory and Applications of Categories* 44, 2025, no. 37, pp. 1256–1281): next-token probabilities define a category of texts "in the sense of Bradley, Terilla, and Vlassopoulos"; its magnitude function is a sum over prompts of Tsallis entropies plus the number of possible outputs, and its derivative recovers a sum of Shannon entropies, "which justifies seeing magnitude as a partition function".
- Her reading [C, Q]: "an intriguing connection between entropy and topology"; "This feels like just the first rung in a very tall ladder."
- Leans: capture A4 and S4 (entropy, with "is" as the limit). **Proposal:** two to three sentences for the 2025 paper, one clause for the 2021 operad paper.

**e. Exposition.** The Math3ma blog, first post 1 February 2015 ("A Math Blog? Say What?"), written as a study aid for graduate mathematics [C, B1; M]; "What is Applied Category Theory?" (arXiv September 2018, 50 pages, after the 2018 Applied Category Theory workshop: functorial semantics, compositionality, monoidal categories, decorated cospans; chemical reaction networks and natural language processing) [C, A 1809.05923]; *Topology: A Categorical Approach*, with Tyler Bryson and John Terilla (MIT Press, 2020; 168 pp.), "A graduate-level textbook that presents basic topology from the perspective of category theory" [C, About; nLab; OL]; PBS *Infinite Series*. Leans: the plan's Tools guides ("existing teaching material (Bradley's math3ma posts)"). **Proposal:** two to three sentences; works in Key works.

**f. Summary only, no lean.** "Translating and Evolving: Towards a Model of Language Change in DisCoCat" with Lewis, Master and Theilman (EPTCS 283, 2018) [C, A 1811.11041]: one clause at most, as the language-piece note already says; its "catalogue of meanings" wording is not to be echoed unquoted. "Towards Structure-Preserving Quantum Encodings" with Parzygnat, Vlasic and Pham (arXiv December 2024; *Physical Review Research* 7, 041001, 2025) [C, AS; About for the journal]: one clause on her quantum machine-learning work at SandboxAQ (Reading: that it was SandboxAQ work rests on the paper's affiliation, not checked in the PDF). "Probabilistic Graphical Models and Tensor Networks: A Hybrid Framework" (2021): discard.

**Her stated limits** (body, not a closer; all [C, Q], Quanta, 9 April 2025): "I don't want to say 'formed in the human mind,' because who knows how the brain works"; "I don't know what's actually happening inside transformers. I'm not sure anybody does. But maybe this can be a conversation starter"; on meaning in "bare-bones syntax": "In the linguistic community, that's not an agreed-upon fact ... Linguists have debated over whether you need a world model to extract meaning from written language."

---

## 3. What would link to the page

Nothing links now. Candidates once it is built:
- Persons index and the B name line (required).
- The category theory subject, linguistics paragraph (line 44), and later its enriched piece and language piece (planned).
- The structuralism subject, if it takes the 2024 claim of a return (Option B, category-theory-llms-research).
- Tools A–Z, category theory page (`/tools/a-z/c/category-theory/`): prior art, if the line is added there.
- Bottom row: the glossary entry *Continuation* and *What is a language?*, if they come to name the line (downward links allowed).
- The *Why a cathedral?* post (planned); the drafted *Cathedral Cavern* post (Jules's call).
- Person to person: Lawvere's page, only if its 1973 entry names the use; not needed.

---

## 4. Proposed page outline

**Front matter.** Title "Tai-Danae Bradley" (no dates, as Kolchinsky). Description, for example: "Tai-Danae Bradley: language as a category of texts weighted by the probability of extension, meaning through the Yoneda embedding, formal concepts, magnitude and entropy, and the Math3ma blog."

**Persons index**, after F. H. Bradley:
`- [Bradley, Tai-Danae](/positioning/persons/b/bradley-td/) · mathematician<span class="kw">A mathematician who applies category theory to language and to the text statistics language models learn from. Known for treating language as a category of texts enriched over probabilities (with Terilla and Vlassopoulos, 2021), for follow-ups on formal concepts and on magnitude and entropy, and for the Math3ma blog.</span>`
Name line: `[Tai-Danae&nbsp;Bradley](/positioning/persons/b/bradley-td/)` between F. H. Bradley and Robert Brandom.

**Life (no heading).** First sentence: who she is (a mathematician who applies category theory to language); external link to her own page (math3ma.com/about), as no SEP or Wikipedia entry exists. Then: City College of New York (entered 2008; BS mathematics and physics, 2014); PhD, CUNY Graduate Center, 2020, under John Terilla, "At the Interface of Algebra and Statistics"; the Math3ma blog from 2015; co-host of *Infinite Series* (2017–2018); postdoc at X; research mathematician at SandboxAQ (dated); visiting research professor of mathematics and computer science at The Master's University since 2021, co-founder and executive director of its Math3ma Institute; the textbook with Bryson and Terilla (2020).

**Key concepts** (bold term + paragraph):
1. *Quantum probability and statistics* (§ 2a).
2. *Language as an enriched category* (§ 2b, the long one: the 2020 predecessor, the 2021 construction, the "inspirational, but incomplete" frame, Lawvere credited, her own account).
3. *Nuclei and formal concepts* (§ 2c, short; with Gastaldi and Terilla).
4. *Magnitude and entropy* (§ 2d).
5. *Exposition* (§ 2e), or fold into the life and Key works.
Her stated limits go into 2 and 4 where the work is described, in her words.

**Closer.** None proposed. A named presser aimed at her work was not found: Bender and Koller (2020) wrote before the line's language papers on models trained on form generally, and it is the 2024 article that answers them (rule: check whom the critic aimed at). Their dispute fits the language piece or the structuralism subject; this page names it in one sentence inside entry 3 or points there. Open for Jules.

**Key works** (no Wikipedia articles; plain text): the thesis (2020); "Modeling Sequences with Quantum States" (2020); *Topology: A Categorical Approach* (2020); "Language Modeling with Reduced Densities" (2021); "An Enriched Category Theory of Language" (2021/2022); "Entropy as a Topological Operad Derivation" (2021); "The Structure of Meaning in Language" (2024); "The magnitude of categories of texts enriched by language models" (2025); "What is Applied Category Theory?" (2018).

**See also.** Probably empty: the body links category theory, Lawvere and, through entry 3, structuralism or Saussure.

**Co-authored work.** Nothing for the convention to divide yet, since no co-author has a page. If Terilla or Gastaldi get pages later, the 2021 paper stays carried here and the 2024 article goes to Gastaldi or the language piece.

---

## 5. Safe-writing flags

- **No birth year**: none sourced; never inferred from the 2008 entry or the 2014 degree.
- **Richmond, basketball**: both are stated by her and by CCNY or Quanta, so they are publishable; whether the page needs them is a headlines call. Suggestion: the basketball clause as formation (it explains the late turn to mathematics), Richmond out.
- **Faith and the institution.** The university is evangelical, and the Math3ma Institute's own line is "esteeming the voice of Christ in the sciences" [C, Inst]; on the MGB page she describes herself as "a Christ-follower" and explains the blog's name through *mathetes* [C, MGB]. Rule already set for her: roles stated as facts, no beliefs attributed. The page names the university and the institute with her titles. If the institute needs a gloss, use its neutral self-description, "A hub for research and outreach in the sciences at The Master's University" [C, Inst]. No beliefs attributed, and the university's doctrines not described.
- **Standing, not work**: drop "popular" (Quanta's and the university's word for the blog), drop the MGB honour unless Jules wants it, no "leading" or "pioneering". The blog's size ("well over a hundred posts", from the drafted post) is [U].
- **Affiliations dated.** "since 2021" for the university; SandboxAQ with its 2024 date, or "by 2024"; the X postdoc with no end date.
- **Quotations.** Only those marked [C] above; the Quanta interview is "condensed and edited" [C, Q], so attribute it to the interview ("she told *Quanta Magazine*").
- **Word test**: § 2b ("extension", not "continuation"; "meaning" quoted as theirs).

---

## 6. Open checks

1. Start date at Alphabet's Sandbox team and SandboxAQ; whether she is still there in 2026 beyond the university's profile (no LinkedIn or SandboxAQ page found).
2. The CUNY GC news item (November 2020) for the X postdoc's start; *Math Horizons* 29(2) interview (not tried).
3. MIT Press page for the book's exact date and description (blocked); Open Library gives 2020, 168 pp.
4. *Physical Review Research* 7, 041001 (2025) seen only on her About page; the APS page was not opened.
5. For the drafted post (Jules's call, for information only): the quote "we just looked at what LLMs have access to" is from her Math3ma post of 1 February 2025, not from Quanta [C, M]; "fighting through the fog" and "by hand with pen and paper" were not found in the pages opened (About, the first post, the magnitude post, MGB) [U]; "Calculus III" matches her own "Calculus 3" [C, MGB].
6. The *Notices* passages are reused from Terilla's copy (prior); ams.org itself is still blocked.

## 7. Placement options

- **A (as decided):** the person page above, built after or together with the category theory language branch so that entry 3 and the dispute have a place to point to.
- **B:** the page now, with entries 1, 2 and 4 in full and entry 3 kept to two sentences; the language piece added later takes over the field placement and the dispute.
- Either way: the persons index and name line; the category theory subject's linguistics paragraph gains the line and the link (subject first, per backing-flows-down, since the tools page and the posts lean on it).

## 8. Discard list

- The undergraduate number-theory paper (Gaussian integers, *Involve* 2016) and her undergraduate research programme.
- "Probabilistic Graphical Models and Tensor Networks" (2021).
- Podcast and video appearances (Mindscape, 3Blue1Brown, Cartesian Cafe, fAQ, My Favorite Theorem), the Chalkdust article and the n-Category Café summary: Key works and the life do not need them.
- The blog's name etymology and its religious reading.
- The MGB honour (unless Jules wants it); "popular".
- The Sandbox/SandboxAQ corporate history beyond "spinout from Alphabet" if needed at all.

---

## Sources

- **About.** Tai-Danae Bradley, About page, https://www.math3ma.com/about (fetched 2026-12-18; footer © 2015–2025).
- **M.** Bradley, "Magnitude, Enriched Categories, and LLMs", Math3ma, 1 February 2025, https://www.math3ma.com/blog/magnitude-enriched-categories-and-llms
- **B1.** Bradley, "A Math Blog? Say What?", Math3ma, 1 February 2015, https://www.math3ma.com/blog/a-math-blog-say-what ; home page archive list, https://www.math3ma.com/
- **Q.** Joseph Howlett, "Where Does Meaning Live in a Sentence? Math Might Tell Us", *Quanta Magazine*, 9 April 2025, https://www.quantamagazine.org/where-does-meaning-live-in-a-sentence-math-might-tell-us-20250409/ (full text).
- **TMU.** The Master's University faculty profile, https://www.masters.edu/faculty_staff_bio/tai-danae-bradley/ (fetched 2026-12-18).
- **TMU-N.** "TMU Unveils Academic Research Institute for STEM Fields", https://masters.edu/master_tmu_news/tmu-unveils-academic-research-institute-for-stem-fields/ (her article, originally 30 October 2021).
- **Inst.** The Math3ma Institute home page, https://www.math3ma.institute
- **AW.** CUNY Academic Works record, https://academicworks.cuny.edu/gc_etds/3719
- **CCNY-G.** "Great Grads – Tai-Danae Bradley", https://www.ccny.cuny.edu/commencement/bradley (last updated 30 July 2015).
- **CCNY-M.** CCNY Mathematics, "Tai Danae-Bradley on PBS", https://math.sci.ccny.cuny.edu/news-item/tai-danae-bradley-on-pbs
- **MGB.** Mathematically Gifted & Black, 2024 honoree page, https://mathematicallygiftedandblack.com/honorees/tai-danae-bradley/
- **SF.** Simons Foundation, "Watch: Math and Physics Collide in the Collaboration of Mathematician Tai-Danae Bradley and Physicist Miles Stoudenmire", 8 December 2021, https://www.simonsfoundation.org/2021/12/08/watch-math-and-physics-collide-in-the-collaboration-of-mathematician-tai-danae-bradley-and-physicist-miles-stoudenmire/
- **UNL.** University of Nebraska–Lincoln, Department of Mathematics, speaker profile, https://math.unl.edu/person/tai-danae-bradley/
- **nLab.** https://ncatlab.org/nlab/show/Tai-Danae+Bradley
- **OL.** Open Library, ISBN 9780262539357, https://openlibrary.org/isbn/9780262539357.json
- **A.** arXiv abstract pages: 2004.05631, 1809.05923, 2007.03834, 1910.07425, 2107.09581, 2106.07890, 2501.06662, 1811.11041.
- **AS.** arXiv author search "Bradley, Tai-Danae", newest first (11 results).
- **P.** Bradley, Terilla, Vlassopoulos, arXiv 2106.07890v2, PDF: pp. 3–4 and § 5 read for the frame and the Lawvere citations.
- **N** (prior). Bradley, Gastaldi, Terilla, *Notices of the AMS* 71(2), 2024, read from Terilla's copy in `submissions/category-theory-llms-research.md` (S1).
- Prior notes as named in the text: `research-language-piece.md`, `research-enriched.md`, `research-meaning-map.md`.

**Blocked or unreadable this round:** www.gc.cuny.edu (Cloudflare block); topology.mitpress.mit.edu (pubpub Cloudflare block); mitpress.mit.edu (403); thebrilliant.com (server error); careerplan.commons.gc.cuny.edu (captcha); academicworks.cuny.edu search (403; the record page opened); qcpages.qc.cuny.edu (no response); sandboxaq.com (no profile found, 404). Not tried: maa.tandfonline.com (*Math Horizons*), journals.aps.org.

---

## Cold check (2026-12-18)

A second researcher re-opened the sources. The [C] facts hold; these corrections apply over the note:

- **Word test, corrected.** "Continuation" is the authors' own word throughout the 2021 paper (p. 2 "text continuations"; p. 5 "the expression y is a continuation of x"; p. 22; p. 25 "LLMs learn probability distributions on text continuations"); "extends" is the formal definition (p. 11, "the probability that expression y extends expression x"). Both words are theirs. The concern is link direction only: the page uses "continuation" in their sense and does not point to or imply the SPLectrum glossary entry.
- **"Leans", reworded.** No published page leans on the 2021 paper yet; the leaning is the plan and the capture (A1 reads the paper as meaning as continuation). The glossary entry *Continuation* names no source; do not say it leans on her.
- **Fixed points.** "The thesis's fixed points are the seed of the later nucleus" is a reading, and "seed" is a reserved word: write "the fixed-point idea the 2024 nucleus work develops", marked as a reading.
- **Lawvere.** Lawvere 1969 (syntax–semantics duality) sits inside the picture the paper calls "inspirational, but incomplete" (p. 4); Lawvere 1973/1986 is credited for generalized metric spaces on **p. 22** (not p. 21). Keep the two apart; the page does not call Lawvere "incomplete" in its own voice.
- **Lineage wording.** "Consistent with" is the paper's word for Horwich's use theory and dynamic semantics (p. 15); Harris is acknowledged as predecessor (p. 4, "the so called distributional hypothesis"). Wittgenstein and Firth are not named in the paper (text search).
- **Math3ma blog.** Begun in 2015 while she prepared for her qualifying exams, to explain graduate mathematics accessibly (both aims in the first post), not only "a study aid".
- **Magnitude.** The magnitude function belongs to "an associated generalized metric space of texts".
- **Closer.** "Bender and Koller wrote before the line" is roughly right for her papers but the line has 2017 papers: soften to "not aimed at this line"; no closer holds.
- **Cross-reference:** category-theory-llms-research § 1.5, not § 1.4.
- **Dates.** Her About page is undated (two footers, 2023 and 2025): give affiliations with dates or source years. Optional index-line clause: her stated interests "category theory, machine intelligence, and quantum physics" (UNL).
