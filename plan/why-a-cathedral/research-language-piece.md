# Why a cathedral: the language piece, sources checked — research note

Research note, 2026-12-18. Question: the sources for the planned language piece of the category theory subject, checked at source: Lambek, DisCoCat and DisCoCirc, the Bradley–Terilla line, Gastaldi's structuralist papers, Willerton on the nucleus. For each: exact title, authors, year, venue, a headline of one to three sentences, and a quotation the piece could lean on. Nothing here is a decision.

**Marks.**
- **[C]** checked against a source opened in this round, named by its key (list at the end).
- **[U]** unverified: memory, a search summary, or a citation in another work that was not itself opened.
- A sentence starting "Reading:" is this note's own inference, not a source's statement.

**Access.** arxiv.org, link.springer.com, tac.mta.ca, giannigastaldi.com, en.wikipedia.org, raw.githubusercontent.com, web.archive.org and one CMU course page answered. Refused: tandfonline.com (403), golem.ph.utexas.edu (no connection; the two blog posts were read in Wayback copies instead). jstor.org answered but was not needed (a JSTOR scan of the 1958 paper was read from a CMU course page).

---

## What the site holds now

- [C] The category theory subject (`/positioning/subjects/c/ct/`) has one sentence: "Lambek's categorial grammar and the DisCoCat programme apply categorical methods to syntax and meaning", with Wikipedia links for both.
- [C] The tools page (`/tools/a-z/c/category-theory/`) gives Lambek "categorical grammar. Syntax as a pregroup, where grammatical types compose by adjunction. The first systematic use of CT as a tool for language structure", and DisCoCat a line naming Coecke, Sadrzadeh and Clark.
- [C] The draft post *The Cathedral Cavern* (2026-12-20) names Tai-Danae Bradley, Terilla and Vlassopoulos and links the 2021 paper on arXiv (drafted posts are Jules's call; noted only so the piece does not contradict it).
- No page for Lambek, Coecke, Sadrzadeh, Clark (Stephen), Bradley (Tai-Danae), Terilla, Vlassopoulos, Gastaldi, Vigneaux, Willerton or Pavlovic. Nothing on pregroups (beyond the tools line), DisCoCirc, Isbell completion, the nucleus or formal concept analysis.
- **Collisions.** `bradley` = F. H. Bradley; `clark` = James Clark (DisCoCat's Clark is Stephen Clark). The site's Saussure (`/positioning/persons/s/saussure/`), Chomsky, Lawvere and the structuralism and semiotics subjects exist and are the natural link targets.
- **A word to flag on the existing lines (for a sweep, not an edit here).** "Categorial" in "categorial grammar" names syntactic categories (types), not category theory: Wikipedia, "types (also called categories)" [C, S11]. Lambek 1958 builds "a calculus of types, which is related to the well-known calculus of residuals" [C, S1 p. 154]; it uses no category theory. Pregroups come forty years later [C, S2], and the step into category theory proper is DisCoCat's: pregroup reductions "'lifted' to morphisms in a category" [C, S3]. So the tools page's "categorical grammar ... syntax as a pregroup ... the first systematic use of CT" runs 1958 and 1999 together and calls the 1958 work category theory. Whether Lambek himself gave the calculus a categorical reading later (his 1968–69 work on deductive systems as categories) is [U]; settle it before any page says so.

---

## 1. Lambek

**1958.** [C, S1] Joachim Lambek, "The Mathematics of Sentence Structure", *The American Mathematical Monthly* 65(3), March 1958, pp. 154–170.
- **Headline.** Words get syntactic types built from two primitives (s, sentences; n, names) by two divisions, x/y and y\x, so that checking whether a string is a sentence becomes a calculation on its types. It extends Ajdukiewicz and Bar-Hillel into "a calculus of types", and the decision problem is solved with a Gentzen-style procedure (pp. 154–155).
- **Quotation.** "The aim of this paper is to obtain an effective rule (or algorithm) for distinguishing sentences from nonsentences, which works not only for the formal languages of interest to the mathematical logician, but also for natural languages such as English, or at least for fragments of such languages." (p. 154). And, on its limits: "The reader should not be surprised if he discovers considerable leakage across the line dividing sentences from nonsentences", closing with Sapir's "All grammars leak." (p. 154).
- **Context, one clause each.** The acknowledgement thanks Bar-Hillel and Chomsky; a footnote records that "Chomsky ... believes that such methods can describe only a small proportion of the sentences of a natural language" (p. 154). The paper says it is "addressed to mathematicians with at most an amateur interest in linguistics" (p. 154).

**Pregroups.** [C, S2] J. Lambek, "Type Grammar Revisited", in *Logical Aspects of Computational Linguistics* (LACL '97), Lecture Notes in Computer Science (LNAI) 1582, Springer, 1999, pp. 1–27.
- **Headline.** Types become elements of a pregroup, an ordered monoid in which each type has a left and a right adjoint, and a string is a sentence when its types multiply down to s. The abstract: "By a pregroup we mean a protogroup which also satisfies 1 ≤ aaˡ and 1 ≤ aʳa, rendering aˡ a left adjoint and aʳ a right adjoint of a. A pregroup is precisely a poset model of classical non-commutative linear logic in which the tensor product coincides with its dual."
- This settles the date question left open in `submissions/person-candidates-research.md` (open check 3): the pregroup paper is the 1997 conference, published 1999 [C, S2]. Where the "1993" came from is [U] (perhaps Lambek's bilinear-logic paper of that year); the current Wikipedia article no longer gives it [C, S11].

**Word test.** "Syntactic type" and "pregroup" are Lambek's own terms; "categorial" is the tradition's (from syntactic categories); "Lambek calculus" is the later name for the 1958 system [U for the naming history].

## 2. DisCoCat and DisCoCirc

**DisCoCat.** [C, S3] Bob Coecke, Mehrnoosh Sadrzadeh and Stephen Clark, "Mathematical Foundations for a Compositional Distributional Model of Meaning", arXiv 1003.4394, submitted 23 March 2010; journal field: "Lambek Festschirft [sic], special issue of Linguistic Analysis, 2010". Volume and pages [U: *Linguistic Analysis* 36, pp. 345–384].
- **Headline.** Word meanings are vectors from distributional statistics; grammar is a Lambek pregroup; the pregroup's type reductions are lifted to maps between vector spaces, so a sentence's meaning is computed from its words' meanings along its grammar. All sentences land in one space, so any two can be compared, and the whole has a diagrammatic calculus.
- **Quotation.** "This mathematical framework enables us to compute the meaning of a well-typed sentence from the meanings of its constituents." "Importantly, meanings of whole sentences live in a single space, independent of the grammatical structure of the sentence." (abstract).

**DisCoCirc.** [C, S4] Bob Coecke, "The Mathematics of Text Structure", arXiv 1904.03478, v1 6 April 2019, v2 28 February 2020; published in *Joachim Lambek: The Interplay of Mathematics, Logic, and Linguistics*, Outstanding Contributions to Logic 20, Springer, 2021, pp. 181–217 [C, S5]. Editors [U: Claudia Casadio and Philip J. Scott].
- **Headline.** From sentences to whole texts: a word's meaning is no longer a fixed state but a system whose state evolves, and each sentence is a gate in a circuit that updates the meanings of the words it involves. A text becomes one string diagram.
- **Quotation.** "While in DisCoCat all meanings are fixed as states (i.e. have no input), in DisCoCirc word meanings correspond to a type, or system, and the states of this system can evolve. Sentences are gates within a circuit which update the variable meanings of those words." (abstract). Reading: this is the one point where the grammar-first programme makes meaning change along a text; it may matter to the capture's continuation theme (A1–A2), as contrast or as company.
- **Follow-on, one clause.** [C, S6] Wang-Mascianica, Liu and Coecke, "Distilling Text into Circuits" (arXiv 2301.10595, January 2023) realises DisCoCirc "for a substantial fragment of English" and claims text circuits are largely independent of word order and other "grammatical bureaucracy". The lambeq software, the quantum-hardware work and Coecke's company are covered in `submissions/category-theory-llms-research.md` § 3.2 and stay off the piece (discard list).
- **A bridge, one clause at most.** [C, S7] Bradley, Lewis, Master and Theilman, "Translating and Evolving: Towards a Model of Language Change in DisCoCat" (EPTCS 283, 2018): DisCoCat "fails to model the fact that language can change"; they model translations between languages and change within one. Word test: the abstract's "a language as a catalogue of meanings" is their phrase; on this site "catalogue" is reserved for the converged common store, so a page should not echo it unquoted.

## 3. The Bradley–Terilla line

**The 2021 paper.** [C, S8, S9] Tai-Danae Bradley, John Terilla and Yiannis Vlassopoulos, "An Enriched Category Theory of Language: From Syntax to Semantics", arXiv 2106.07890 (v1 15 June 2021; v2 18 November 2021, "major revision"); *La Matematica* 1(2), 2022, pp. 551–580, online 11 March 2022, DOI 10.1007/s44007-022-00021-2.
- **Headline.** Texts are objects; the arrow from one text to another carries the probability that the second extends the first, which makes a category enriched over [0, 1] ("syntactical — it describes what goes with what"). The Yoneda embedding sends each text to its copresheaf, the weighted profile of everything it continues into, and that profile is its meaning.
- **Quotation.** "This category is syntactical—it describes what goes with what." (abstract, p. 1). "We regard the [0, 1]-valued copresheaf represented by a text as the meaning of the text, as in dynamic semantics [...], whose slogan is 'meaning is context change potential.'" (p. 2). Word test: "meaning is context change potential" is dynamic semantics' slogan, quoted by them, not their coinage.
- The rest of what the capture uses from this paper is already [C] in `submissions/bradley-meaning-as-relations.md` § 2 (re-checked here: "inspirational, but incomplete", and translation as "a change of coordinates on the space of meanings", both p. 4).

**The *Notices* article.** [C, S10, re-opened; full reading in `submissions/category-theory-llms-research.md` § 1.1] Tai-Danae Bradley, Juan Luis Gastaldi and John Terilla, "The Structure of Meaning in Language: Parallel Narratives in Linear Algebra and Category Theory", *Notices of the AMS* 71(2), February 2024, pp. 174–185, DOI 10.1090/noti2868.
- **Headline.** Run the linear algebra of word embeddings (a word-by-context table, its singular vectors) through category theory instead: the table becomes a profunctor, the singular vectors become its nucleus, the pairs left fixed by the back-and-forth Isbell maps, and with yes/no entries the nucleus is the lattice of formal concepts. On real text, with nothing but context counts, the lattices separate vowels, consonants and digits and find classes such as {could, did, do}. The authors argue this supports "a return to a structuralist approach to language", against Bender and Koller.
- **Quotations** (all checked on re-opening). The aim: "a process that extracts structural features of language from purely syntactical input" (p. 174). The nucleus: "Objects that are fixed up to isomorphism under the composite functors ... are called the nuclei of the profunctor f and are analogous to the left and right singular vectors of a matrix"; "the nuclei are like abstract units" (p. 179). Formal concepts: the fixed objects of the two composite maps "are known as formal concepts" (p. 179). The claim: "the mathematics presented here supports the idea that meaning is inseparable from the multiple formal dimensions inherent in text data" (p. 182); "both form and meaning, signifier and signified, are simultaneously determined by common structural features" (p. 182); "if meaning is at stake in the analysis of syntactic objects, it is entirely due to structural features reflected in linguistic form" (p. 183). Their criticism of neural models: they "fall short since they do not reveal the structural features that are necessarily at work as they perform their tasks" (p. 183). On DisCoCat: "they rely heavily on a choice of grammar" (p. 184). The programme: "formal concepts intricately modulated by real numbers" (p. 184).
- Word test: "formal concept" is Wille's term of art (formal concept analysis), not a claim about concepts in the mind; "nucleus" is the enriched-category term (Willerton's posts, below); "structuralist" is the authors' own word for their position.

**The magnitude paper.** [C, S12, S13] Tai-Danae Bradley and Juan Pablo Vigneaux, "The magnitude of categories of texts enriched by language models", arXiv 2501.06662 (v1 11 January 2025; v2 24 November 2025); *Theory and Applications of Categories* 44 (2025), no. 37, pp. 1256–1281, published 10 November 2025. This is the title the capture had removed: confirmed, and the second author is Juan Pablo Vigneaux.
- **Headline.** From a real language model's next-token probabilities they build the [0, 1]-enriched category of texts explicitly and compute its magnitude, a general size measure for enriched categories. The magnitude turns out to be a sum, over prompts, of the Tsallis entropies of the next-token distributions, plus the number of possible outputs; its derivative gives a sum of Shannon entropies.
- **Quotation.** "The magnitude function of that space is a sum over texts (prompts) of the t-logarithmic (Tsallis) entropies of the next-token probability distributions associated with each prompt, plus the cardinality of the model's possible outputs. A suitable evaluation of the magnitude function's derivative recovers a sum of Shannon entropies, which justifies seeing magnitude as a partition function." (abstract).

**The 2026 types paper.** Found; it exists. [C, S14] Juan Luis Gastaldi, Samantha Jarvis, Thomas Seiller and John Terilla, "A calculus of types in Isbell nuclei", arXiv 2606.03369 (v1 2 June 2026; v2 6 November 2026); no journal reference on arXiv. Bradley is not an author.
- **Headline.** Two constructions from different fields give the same objects: types in linear logic (sets closed under a double "orthogonality" test) and the nucleus of a quantitative relation. From a minimal datum (a product and a real-valued measurement), repairing the product of types yields "a noncommutative Lambek calculus, derived directly from execution and orthogonality rather than imposed".
- **Limit, for the headline.** Pure mathematics: no corpus, no probabilities, no language model; whether text statistics supply such a datum is not addressed (body read in part in `submissions/category-theory-llms-research.md` § 1.2, "Corrected"). Reading: it closes a circle with section 1 (Lambek's calculus comes out instead of being put in), and a page should say exactly that much and no more.
- **Companion, one clause.** [C, S15] Same four authors, "Projective metric geometry of tropical nuclei: gap matrices, event loci, and order chambers", arXiv 2601.07900 (January 2026, v2 April 2026): the nucleus of a real matrix as geometry, with "formal concept lattice towers" by threshold.
- [C, S16, S17] arXiv author searches find no 2026 paper by Bradley; her latest listed is the magnitude paper (2025, with a December 2024 quantum-encoding paper before it). Terilla's two 2026 papers are the two above.

## 4. Gastaldi's structuralist papers

**2021, *Philosophy & Technology*.** [C, S18, S19] Juan Luis Gastaldi, "Why Can Computers Understand Natural Language? The Structuralist Image of Language Behind Word Embeddings", *Philosophy & Technology* 34(1), 2021, pp. 149–214 (online 14 May 2020), DOI 10.1007/s13347-020-00393-9; open access. Springer's metadata carries the main title only; the subtitle is on the author's version.
- **Headline.** Word embeddings (word2vec) work because they implicitly factorise a word-by-context matrix; the theory of meaning this implies is not the "use theory" usually invoked with the distributional hypothesis but the structuralism of Harris, Saussure and Hjelmslev. He calls it "the structuralist hypothesis": meaning as the effect of structure.
- **Quotations** (page numbers of the author's version, S19, file 1.0.2023.02.16; journal pages not checked). "That is what we can call the structuralist hypothesis: the idea that distributional properties convey meaning only through the action of a latent structure determining possible semantic values" (§ 5.2, p. 54). In the conclusion, what "we called 'the structuralist hypothesis'" is "namely the idea that meaning is the effect of structure", and the mechanism found throughout is "the duality between terms and contexts, and a principle of equivalence between terms and between contexts related through bi-duality", typical of approaches in which the organisation of language is "derived from within the practice of language itself, as an emergent structure" (§ 6, p. 57).
- **Word test, and a point for the glossary's "language game".** Gastaldi reads Wittgenstein: "rather than Wittgenstein's notion of 'use', this unusual image of language is best captured by his conception of language as a 'game'", where "strict rules, and not subjective decisions, govern the conditions under which certain practices are to be considered meaningful practices of that game" (§ 4, p. 36). That is Gastaldi's reading, reception to be reported as such, not Wittgenstein's own claim. "Structuralist hypothesis" is Gastaldi's coinage ("what we can call").

**2021, *Interdisciplinary Science Reviews*.** [C, S20, S18 for the venue] Juan Luis Gastaldi and Luc Pellissier, "The Calculus of Language: Explicit Representation of Emergent Linguistic Structure Through Type-Theoretical Paradigms", *Interdisciplinary Science Reviews* 46(4), 2021, pp. 569–590, DOI 10.1080/03080188.2021.1890484 (author's version read for the abstract; the journal's site refused).
- **Headline.** The distributional hypothesis behind neural models is "a simplified version of the classic structuralist hypothesis"; they reread the structuralist programme with proof theory, treating paradigms (classes of mutually substitutable units) as formal types defined through interaction. Reading: this is the philosophical root of the 2026 types paper.
- **Quotation.** "We suggest that the latter can be understood as a simplified version of the classic structuralist hypothesis, at the core of a program aiming at reconstructing grammatical structures from first principles and analysis of corpora." (abstract).
- Also listed on his publications page, title only: Gastaldi and Pellissier, "The Logic of Language: from the Distributional to the Structuralist Hypothesis through Types and Interaction", preprint, December 2020 [C, S18]. Not read.

**For the person-page discussion, not the piece.** [C, S18] His own page: "a philosopher and a computer scientist, specialized in the philosophy of language and formal sciences"; former Marie Skłodowska-Curie fellow at ETH (D-GESS), now at ETH's Institute for Machine Learning, "pursuing a second PhD in Computer Science"; first PhD Bordeaux III, 2014 (on the mathematisation of logic in the nineteenth century); earlier work on Deleuze, Lyotard and Frege. A talk of 20 November 2026 is titled "The Structure Before the Tokens: Neural Language Models and the Renewal of the Structuralist Hypothesis" (title only).

## 5. Willerton on the nucleus and Isbell completion

**The paper.** [C, S21, S22] Simon Willerton, "Tight spans, Isbell completions and semi-tropical modules", *Theory and Applications of Categories* 28 (2013), no. 22, pp. 696–732, published 22 August 2013; arXiv 1302.4370 (18 February 2013).
- **Headline.** For Lawvere's generalised metric spaces, the categorical Isbell completion is the analogue of the classical "tight span" of a metric space, and coincides with the directed tight span of Hirai and Koichi. Reading: this is the geometric side that Gaubert and Vlassopoulos (2024) later use for texts; it is cited in the *Notices* article as part of the nucleus programme ("Wil13", p. 184–185) [C, S10].

**The blog posts.** [C, S23, Wayback copies; the n-Category Café itself refused] Simon Willerton, "The Nucleus of a Profunctor: Some Categorified Linear Algebra", *The n-Category Café*, 19 August 2013; "Formal Concept Analysis", 2 September 2013.
- **Headline.** The nucleus of a profunctor is "the centre, or invariant part" of the adjunction it induces, the enriched analogue of the fixed points of MᵀM for a matrix; with truth values as the enrichment, the nucleus of a relation is the concept lattice of formal concept analysis. This is exactly the parallel the 2024 article builds on.
- **Quotation.** "The concept lattice is the nucleus N(I) of the relation I." (2 September 2013).
- **Credit as he gives it (one clause, no priority story).** He learnt the nucleus "in a recent paper by Dusko Pavlovic", "Quantitative Concept Analysis" (LNCS 7278, 2012), and notes the construction "does seem to have been described before for categories enriched over quantales" (Gutiérrez García and others, 2010) (19 August 2013).

---

## Open checks

1. Lambek's own categorical reading of his calculus (late 1960s) [U]: needed only if a page says the 1958 calculus is category theory. The tools-page line (above) is the sweep item either way.
2. DisCoCat's published volume and pages (*Linguistic Analysis* 36) [U]; the Lambek volume's editors [U].
3. Gastaldi 2021: quotations paginated by the author's version; if a page gives journal page numbers, map them on the Springer PDF (reachable).
4. The types paper's venue: arXiv v2 (6 November 2026) carries no journal reference; the earlier note read it as submitted to *Logical Methods in Computer Science* from the PDF.
5. Formal concept analysis date: Wikipedia has Wille 1981; Willerton cites Wille's paper in *Ordered Sets* (Springer, 1982). A detail; matters only if a page states a year.
6. Outside this topic, but the piece names them: Bender and Koller (2020) at source (aclanthology.org, not tried), and Harnad, for the counter-position.

## Placement proposal (options, not decisions)

- **A. The language piece as planned (plan § 2.1), told in three strands with dates:** grammar as a calculus of types (Lambek 1958; pregroups 1999); composition along a grammar (DisCoCat 2010; DisCoCirc 2019/2021, where word meanings evolve through a text); structure from statistics (the 2021 paper, the 2024 nucleus and formal concepts, magnitude 2025, the 2026 types paper with its stated limit). Willerton and Pavlovic in one sentence as where the nucleus comes from, pointing to the enriched piece for the mathematics. The 2024 article's own sentence on DisCoCat ("a choice of grammar") is the field's own contrast between strands two and three, so the piece need not supply one.
- **B. Structuralism subject: one line** for Gastaldi's "structuralist hypothesis" (2021) and the 2024 claim of "a return to a structuralist approach to language", with Bender and Koller as the named opponents. Already in plan § 2.4; Gastaldi 2021 is the source it should cite first.
- **C. Lawvere page: optional half-line** that his generalised metric spaces are where Isbell completion was later read as a tight span (Willerton 2013). Only if the Isbell-duality line goes in (plan § 2.4).
- **D. Sweep item for the tools page and the subject's one sentence:** "categorial" against "categorical", and 1958 against 1999 (above). The subject page backs the tools page, so the subject's wording comes first.
- **E. Person pages: collaborative call.** What this round adds: Lambek's 1958 paper and the pregroup paper are now checked, which strengthens his case as the field's historical principal; Gastaldi's own structuralist papers (2020–21) and his self-description as a philosopher make him the one person in the line whose work is philosophy of language, which strengthens his case beside Bradley and Terilla. Coecke as principal of DisCoCat/DisCoCirc. Vlassopoulos, Vigneaux, Willerton, Pavlovic, Jarvis, Seiller, Pellissier, Sadrzadeh and Clark: mentions on the subject, no case made here.
- **F. Gastaldi's Wittgenstein-as-game reading:** possible material for wherever the site discusses language games (glossary, the close-affinity piece), reported as Gastaldi's reading. Not for the neutral language piece beyond one clause, if at all.

## Discard list

- Quantum hardware, lambeq releases and Coecke's companies (already in the earlier note; off the piece).
- "Distilling Text into Circuits" beyond one clause; the claim that text circuits "may capture that what is truly universal beneath grammar" is the authors' and would need staging to report fairly.
- Bradley, Lewis, Master and Theilman (2018) beyond one clause, and their "catalogue" wording.
- The theorems of the tropical-nuclei paper (Isometry, Events, Centering).
- The tight-span mathematics and semi-tropical modules in Willerton's paper.
- Who first described the nucleus (Pavlovic 2012 against the 2010 quantale paper): a priority detail that does not change the headline.
- Gastaldi's tokenisation papers with Cotterell's group, and his earlier work on Deleuze, Lyotard and Frege: person-page material at most.

---

## Sources opened

- **S1.** Lambek, "The Mathematics of Sentence Structure", *Amer. Math. Monthly* 65(3), 1958, pp. 154–170; JSTOR scan read in full for pp. 154–155 from https://www.cs.cmu.edu/~fp/courses/15816-f16/misc/Lambek58.pdf
- **S2.** Springer chapter page, Lambek, "Type Grammar Revisited", https://link.springer.com/chapter/10.1007/3-540-48975-4_1 (metadata and abstract).
- **S3.** arXiv 1003.4394, abstract page.
- **S4.** arXiv 1904.03478, abstract page.
- **S5.** Springer chapter page, https://link.springer.com/chapter/10.1007/978-3-030-66545-6_6 (metadata).
- **S6.** arXiv 2301.10595, abstract page.
- **S7.** arXiv 1811.11041, abstract page.
- **S8.** arXiv 2106.07890, abstract page; PDF of v2 searched (pp. 1, 2, 4, 11).
- **S9.** Springer article page, https://link.springer.com/article/10.1007/s44007-022-00021-2 (metadata).
- **S10.** *Notices of the AMS* 71(2), 2024, pp. 174–185, from John Terilla's copy: https://raw.githubusercontent.com/jterilla/jterilla.github.io/main/rnoti-p174.pdf (re-opened; the quoted passages checked).
- **S11.** English Wikipedia, "Pregroup grammar" and "Categorial grammar", wikitext as of 2026-12-18.
- **S12.** arXiv 2501.06662, abstract page.
- **S13.** TAC abstract page, https://tac.mta.ca/tac/volumes/44/37/44-37abs.html
- **S14.** arXiv 2606.03369, abstract page.
- **S15.** arXiv 2601.07900, abstract page.
- **S16.** arXiv author search, "Bradley, Tai-Danae" (newest first).
- **S17.** arXiv author search, "Terilla, John" (newest first).
- **S18.** Gastaldi's site: home page and https://www.giannigastaldi.com/p.publications.html ; Springer article page for 10.1007/s13347-020-00393-9 (metadata and abstract).
- **S19.** Gastaldi 2021, author's version: https://www.giannigastaldi.com/assets/pdf/pubs/Gastaldi2021.pdf (title page, § 4 p. 36, § 5.2 p. 54, § 6 p. 57).
- **S20.** Gastaldi and Pellissier 2021, author's version: https://www.giannigastaldi.com/assets/pdf/pubs/GastaldiPellissier2021.pdf (title page and abstract).
- **S21.** TAC abstract page, https://tac.mta.ca/tac/volumes/28/22/28-22abs.html
- **S22.** arXiv 1302.4370, abstract page.
- **S23.** Wayback copies of https://golem.ph.utexas.edu/category/2013/08/the_nucleus_of_a_profunctor_so.html and https://golem.ph.utexas.edu/category/2013/09/formal_concept_analysis.html (post bodies read in part: openings and the passages quoted).

---

## Cold check (2026-12-18)

A second researcher re-opened the sources. Most of the note holds; these corrections apply over it:

- **Lambek, the corrected headline.** 1958 is a calculus of types ("categorial" in the sense of "type"), with no category theory; its "functors" are the Polish logicians' sense. Lambek's own words: "The word 'category' here means 'type'… Categories as types must be distinguished from the categories in mathematics, introduced by Eilenberg and Mac Lane" ("Remarks on the history of categorial grammar", math.mcgill.ca/barr/lambek/pdffiles/histcat.pdf, undated) [C]. Bar-Hillel, refereeing the 1958 paper, objected to "categorical" in place of "categorial" (same text) [C]. **But** Lambek himself gave the calculus a category-theoretic reading in 1968: "Deductive systems and categories I. Syntactic calculus and residuated categories", *Mathematical Systems Theory* 2, pp. 287–318 [C, title and references only]; and he "viewed semantics as a functor from a residuated monoidal category to a cartesian closed one" (histcat) [C]. So "the step into category theory proper is DisCoCat's" is wrong: Lambek 1968 comes first; DisCoCat (2010) adds the categorical semantics of distributional meaning. "First systematic use of CT for language structure" is defensible for Lambek only on the 1968 work. The CT subject's sentence (line 44) stands; the tools page needs "categorial", 1958 and 1999 kept apart, and any "first" pinned to 1968.
- **1958 footnote** [C, p. 154]: the calculus "is formally identical with a calculus constructed by G. D. Findlay and the present author for a discussion of canonical mappings in linear and multilinear algebra". The 1958 scan holds pp. 154–158 only.
- **Pregroup date.** Wikipedia ("Pregroup grammar", 2026-12-18) still says 1993, with only the 1999 paper as its footnote; close the open check on that basis (1993 unsourced), not on "no longer gives it".
- **"Type Grammar Revisited"** abstract reads "it dual" (sic); quote as found.
- **DisCoCirc volume editors:** Claudia Casadio and Philip J. Scott [C].
- **Gastaldi 2021** is subscription content, not open access; the free copy is on his own site. Crossref carries the subtitle. Gastaldi and Pellissier (ISR) is the open-access one (CC BY-NC-ND).
- **Willerton:** Pavlovic's paper is LNCS 7278 (2012) 260–277 [C].
- **Still open:** DisCoCat in *Linguistic Analysis* 36 pp. 345–384; the body of Lambek 1968; the date of the histcat manuscript.
