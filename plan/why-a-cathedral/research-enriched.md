# Enriched category theory: research note

Purpose: to check at source the material for the enriched piece of the category theory subject (`plan.md`, section 2.1, "The enriched piece") and for the capture's S1a ("Enrichment: where 'could be' comes in"). This is a working note, not a site page. Nothing here is a decision.

Marking: **[C]** = checked against a source I opened, named by its key in the Sources list ("via" when the source is secondary). **[U]** = unverified: memory, a search summary, or a source I could not open. Quotations are as found; page numbers are those printed on the page.

---

## 0. What the site holds (checked 2026-12-18)

- **Category theory subject** (`docs/positioning/subjects/c/ct/index.md`): the Yoneda lemma in one paragraph (line 30), ordinary form only. No "enriched", "Isbell", "Kelly" or "metric" anywhere on the page.
- **Lawvere** (`docs/positioning/persons/l/lawvere.md`): ETCS, toposes, categorical logic, adjointness, the fixed-point theorem. Nothing on metric spaces (1973) or Isbell conjugation (1986); neither paper is in Key works.
- **"Enriched" on the site:** only in the post `docs/_posts/2026-12-20-the-cathedral-cavern.md` (the title of the Bradley–Terilla–Vlassopoulos paper, linked to arXiv). The seed page `docs/seed/category-theory.md` and Tools A–Z `docs/tools/a-z/c/category-theory/` have nothing on enrichment. The glossary entry *Continuation* (`docs/vocabulary/splectrum/index.md`) says "each step weighted by what could follow".
- **Not on the site:** Isbell, Pavlovic, Willerton, Leinster, Gaubert, Vlassopoulos (outside the post), Wille, Bénabou.
- **Slug collision:** `k/kelly` is George Kelly (1905–1967), the psychologist. A page for G. Max Kelly needs its own slug; the existing pattern (`morgan-cl`, `austin-jl`, `huxley-j`) suggests `k/kelly-gm`.

---

## 1. Lawvere 1973, "Metric spaces, generalized logic, and closed categories"

- **Bibliography.** *Rendiconti del Seminario Matematico e Fisico di Milano* XLIII (1973) 135–166; a lecture given on 30 March 1973, received 16 November 1973; the author line reads "dell'Università di Perugia". Reprinted as *Reprints in Theory and Applications of Categories* no. 1 (2002) 1–37, with a new author commentary, "Enriched Categories in the Logic of Geometry and Analysis" [C, S1].
- **What it does,** in his words (p. 136): "we will show below that it is possible to regard a metric space as a (strong) category and that moreover by specializing the constructions and theorems of general category theory we can deduce a large part of general metric space theory." He also hoped the article "can also be read as an introduction to closed categories on the basis of the guiding example of metric spaces considered as strong categories valued in the closed category of nonnegative real quantities" [C, S1].
- **How.** Distances X(a, b) obey "X(a, b) + X(b, c) ≥ X(a, c)" and "0 ≥ X(a, a)" (p. 136): the triangle inequality plays the part of composition and zero self-distance the part of identities. The table on p. 138 sets four cases side by side: metric space (nonnegative real quantities; ≥; sum; zero), category (abstract sets; mapping; cartesian product; one-element set), poset (truth values; entailment; conjunction; true), and V-valued category in general [C, S1].
- **The ordinary axioms are dropped.** "None of our results in this paper will depend on the additional Frechet axioms" (zero distance only between equal points, finite distances, symmetry), p. 138. On non-symmetry, his example is "X(a, b) = work required to get from a to b in mountainous region X" [C, S1].
- **"Generalized logic"** (p. 142): "we may more precisely identify logic with this scheme of interlocking adjoints and then observe that all of logic applies directly to structures valued in an arbitrary closed category V (not only to structures valued in truth-values)." In the same paragraph, the Yoneda embedding of a metric space: "the isometric embedding of a metric space into a space of functions with sup metric is the application of the exactly same principle of logic which in the case V = 2 gives Dedekind's representation of a poset by order ideals" [C, S1].
- **Cauchy completeness.** Kelly reports that "when V = R+, Lawvere [54] has shown A to be the Cauchy completion of the (generalized) metric space A", i.e. the metric notion of completeness turns out to be a categorical one [C via S2, §5.5; the passage in the 1973 text itself not located, U].
- **The 2002 commentary** [C, S1, pp. 1–4]:
  - Origin: "While listening to a 1967 lecture of Richard Swan … I noticed the analogy between the triangle inequality and a categorical composition law. Later I saw that Hausdorff had mentioned the analogy between metric spaces and posets."
  - Its claim: "This connection is more fruitful than a mere analogy, because it provides a sequence of mathematical theorems, so that enriched category theory can suggest new directions of research in metric space theory and conversely".
  - The base: "The closed interval [0, ∞] of real numbers as objects, ≥ as maps, + as 'tensor' and truncated subtraction as adjoint 'hom', constitute a bona fide example of a complete, symmetric, monoidal closed category V".
  - Two of the specialisations he lists: "V-functors are Lip1 maps" and "profunctor composition is Bellman-Fenchel convolution".
  - On the definition: "metric spaces satisfy only the two axioms for a V-category; the evidence is compelling that the usually-given more restrictive definition was too hastily fixed."
  - Truth values inside distances: "The inclusion of V0 into V interprets 'true' as zero distance or 'already achieved', but interprets 'false' as infinite distance or 'unattainably expensive'."
  - Isbell already appears: the monad "which is the composite of the Isbell conjugacies", whose action on subsets "is the formation of the closed convex hull" (in a stated special case).
- **Word test.** The 1973 text (pp. 135–142, the pages read) says "strong categories", "V-valued categories" and "closed category"; the word "enriched" is in the 2002 commentary and in the 1986 article, not in those pages [C, S1, S3]. "Generalized metric space" (Willerton, Bradley–Terilla–Vlassopoulos) and "Lawvere metric space" (nLab) are later names [C, S5, S6, S11].
- A minus-logarithm already appears in 1973, in an example (p. 139: a metric on a convex set, "K(a, b) = inf {− log (α_f)}"). One clause at most; not the probability-to-distance step of section 5 below [C, S1].

## 2. Kelly 1982, *Basic Concepts of Enriched Category Theory*

- **Bibliography.** Cambridge University Press, London Mathematical Society Lecture Note Series 64, 1982; *Reprints in TAC* no. 10, 2005, retyped by volunteers, typos corrected 2012 and 2023. The editors: "There have been requests for its inclusion since we began the series." [C, S2]
- **Headline,** from his Introduction: it answered the lack of any "connected account of the theory"; "Most of the results apply equally to categories and to V-categories, without a word's being changed in the statement or the proof". He cites Lawvere 1973 for the observation that the relevant logic "applies directly to structures valued in an arbitrary [symmetric monoidal] closed category V" [C, S2].
- **Standard reference.** nLab lists it first among "Textbook accounts" of enriched categories and cites its §1.9 and §2.4 for the enriched Yoneda lemma; MacTutor singles it out as "the important book" [C, S12, S8, S14]. No source I opened uses the words "the standard reference": a fair summary, not a quotation.
- **Who started enriched categories,** in Kelly's account: "Perhaps the first to advocate in print the study of enriched categories was Mac Lane [59]; although published in 1965, this represents basically his Colloquium Lectures at Boulder in 1963"; then Linton, Kelly, Bénabou, and Eilenberg and Kelly's "voluminous article" [C, S2]. nLab: the earliest accounts were given independently by Bénabou and by Maranda (1965); Eilenberg and Kelly, "Closed Categories", La Jolla 1965 conference, published 1966 [C, S12, S13]. One sentence on the page; no priority staging.
- **Word test.** Kelly's term is "indexed limits" (Chapter 3), credited to Street, Auderset, and Borceux and Kelly independently; "weighted limit" is the name in use now (nLab) [C, S2, S12].
- **Kelly himself** (for a person-page case): Gregory Maxwell Kelly, born 5 June 1930 at Bondi, died 26 January 2007 in Sydney; BA Cambridge 1953, doctorate there under Shaun Wylie; nLab calls him "the founder of the Australian category theory school" [C, S13, S14].

## 3. Isbell duality and the nucleus

- **Lawvere 1986** is "Taking categories seriously", *Revista Colombiana de Matemáticas* XX (1986) 147–178, *Reprints in TAC* no. 8 (2005) 1–24; written for the 1983 Bogotá workshop and reconstructed "After the original manuscript was stolen" [C, S3].
  - Abstract: "the simple identification of metric spaces as enriched categories over a special closed category. Rejecting the complacent description of that identification as a mere analogy or amusement, its relentless pursuit [8] is continued" ([8] = the 1973 paper) [C, S3].
  - §7, p. 17: "Now an extremely fundamental construction in enriched category theory is the adjoint pair known as Isbell conjugation". Its significance: "the conjugacies are the first step toward expressing the duality between space and quantity fundamental to mathematics: ( )* assigns to each general space the algebra of functions on it, whereas ( )# assigns to each algebra its 'spectrum' which is a general space." For metric spaces he then asks "which closed sets F ∈ F(A) are fixed by the composed Isbell conjugacies for a metric space A" [C, S3]: the fixed points of the round trip, in the metric case.
  - Word test: Lawvere says "Isbell conjugation" / "conjugacy"; "Isbell duality" is the nLab name [C, S3, S9].
- **Isbell's originals.** "Adequate subcategories", *Illinois J. Math.* 4 (1960) 541–552, introduced what Kelly calls density ("The original term used by Isbell … was left adequate") [C via S2, §5.1]. "Structure of categories", *Bull. AMS* 72 (1966) 619–655, with "Normal completions of categories" (1967), are named by nLab as "The original articles on Isbell duality and the Isbell envelope" [C via S9; Isbell's texts not opened, U]. John Isbell, 1931–2005 [C via S15, obituary title].
- **A second Isbell construction,** the tight span (injective hull) of a metric space ("Six theorems about injective metric spaces", *Comment. Math. Helv.*, 1964 [year U]). Willerton's paper "led to understanding a link between two apparently unrelated constructions of Isbell, namely the tight span of metric spaces and the Isbell completion of categories" [C, S5]. A headline only if the page names the tight span at all.
- **The fixed points of the round trip go by several names:**
  - *Nucleus*: Pavlovic, "Quantitative Concept Analysis" (arXiv, 26 April 2012). He generalises formal concept analysis from yes/no relations to proximities in [0, 1]; "PΦQ is called the nucleus of the matrix Φ. Its elements are the Φ-cuts" (Def. 4.9; also "A nucleus of the adjunction", Def. 3.9); "Restricting this decomposition from proxets to discrete posets (i.e. sets) yields FCA"; he compares the decomposition to the singular value decomposition [C, S4]. The earliest use of "nucleus" in this sense among the sources opened; whether the word was used so earlier is not checked [U].
  - *Isbell completion*: Willerton, "Tight spans, Isbell completions and semi-tropical modules", *TAC* 28 no. 22 (2013) 696–732, for generalized metric spaces. He writes: "The Isbell completion of an ordinary category seems to be partly folklore, I learnt of it from Tom Leinster", and notes in a footnote that Pavlovic had considered the Isbell completion of proxets, with "rather different" context and motivation. For a poset the Isbell completion is the Dedekind–MacNeille completion [C, S5]. Willerton also wrote a blog post, "The Nucleus of a Profunctor: Some Categorified Linear Algebra" (listed by nLab; post not opened, date U).
  - *nLab's statement*: "the general adjunction induced by a V-profunctor F is called the Isbell adjunction induced by F. The nucleus of F is the center of this adjunction. In the case where F = Hom, the nucleus is called the reflexive completion." For truth values the adjunction is a Galois connection and the nucleus "a Galois correspondence" [C, S10]. *Reflexive completion* is the name in Avery and Leinster, "Isbell conjugacy and the reflexive completion", *TAC* 36 (2021) [C, as listed in S9].
  - *Gaubert and Vlassopoulos*, "Directed Metric Structures arising in Large Language Models" (arXiv, 20 May 2024): minus-log probabilities of text extensions give a directed metric on texts; they prove their polyhedron "is the lattice closure of (a version of) the so called, Isbell completion"; "All constructions have interpretations in category theory but we don't use category theory explicitly." They credit Lawvere 1973 and Willerton for the [0, ∞] case [C, S7].
  - How Bradley, Gastaldi and Terilla (*Notices AMS*, February 2024) introduce and credit "nucleus": not checked, source blocked [U].
- **Headline for the page:** the round trip between a thing's profiles in two directions (Isbell's conjugation, Lawvere's "extremely fundamental construction") has fixed points; for yes/no relations these are the formal concepts of a context, and for graded relations the same construction gives graded concepts (Pavlovic's nucleus, Willerton's Isbell completion).

## 4. The enriched Yoneda lemma

- **Statement** (nLab): the weak form, the V-natural transformations from hom_C(c, −) to F correspond to the elements of F(c); the strong form, "V^C(hom_C(d, −), F) … ≅ F(d)", an isomorphism inside V; a "density form", every presheaf glued from representables, "sometimes called the density theorem" [C, S8]. Kelly proves the weak form in §1.9 and the strong form in §2.4; in Chapter 3 his "Yoneda isomorphisms" (3.10) say that the limit of G indexed by a representable K(K, −) is GK [C, S2].
- **Plain language, metric case** (Lawvere 1986, p. 16): the Yoneda embedding "reduces in the case V = [0, ∞] under discussion to the fact that A(−, a) is a distance-non-increasing real function for any point of any metric space A, and that the sup-distance between two such functions is equal to the distance between the given points" [C, S3].
- **Plain language, probability case** (Bradley–Terilla–Vlassopoulos 2021, Theorem 1, "The Enriched Yoneda Lemma", and Corollary 1): for a [0, 1]-category, the value between two texts equals the value between their copresheaves, C(y, x) = Ĉ(h_x, h_y); a text's copresheaf is "the meaning of the text" in their framework [C, S6].
- **A gloss the page could use** (mine, built from the above): each object is sent to its profile, its values to and from every object; the lemma says nothing is lost, since the value between two objects can be read off their profiles. With yes/no values this is Dedekind's representation of an order (Lawvere 1973), with distances an isometric embedding, with probabilities BTV's meaning-as-profile.
- **Word test.** The sources name it the "enriched Yoneda lemma" (Kelly, nLab, BTV). "Weighted" belongs to weighted (Kelly: indexed) limits and colimits; "the weighted Yoneda lemma" is not a name found in the sources opened. Suggest "enriched Yoneda lemma" on the page.
- **For the capture (S1a):** the enriched lemma is as exact as the ordinary one, an isomorphism (in BTV an equality of numbers) [C, S2, S6, S8]. The grading, and with it any "could be", sits in the values on the arrows, not in any looseness of the lemma. A point for the discussion of S1a, not a finding against it.

## 5. The three value systems

- **Truth values and distances** side by side: Lawvere's table (poset: truth values, entailment, conjunction, true; metric space: nonnegative reals, ≥, sum, zero) [C, S1, p. 138]; truth values sit inside [0, ∞] as 0 ("true") and ∞ ("false") [C, S1, commentary].
- **[0, 1] with multiplication:** "[0, 1] … is a commutative monoidal preorder with multiplication being the monoidal product, having 1 as the unit"; the syntax category has L(x, y) = π(y|x), "the probability that expression y extends expression x" [C, S6]. Pavlovic: proxets are "categories enriched over the poset [0, 1] viewed as a category, with the monoidal structure induced by the multiplication" [C, S4].
- **Yes/no inside [0, 1]:** BTV: any preorder becomes a [0, 1]-category with values 1 and 0, and "2 := {0, 1} … is itself a commutative monoidal preorder that is closed, a sub-commutative monoidal preorder of the unit interval" [C, S6].
- **Minus the logarithm turns one into the other:**
  - Pavlovic 2012: "The isomorphism − log x : [0, 1] ⇄ [0, ∞] : 2^−x is easily seen to lift to an isomorphism between the category of proxets, as categories enriched over the multiplicative monoid [0, 1] and the category of generalized metric spaces, as categories enriched over the additive monoid [0, ∞]" [C, S4].
  - BTV 2021, §5: "The function − ln : [0, 1] → [0, ∞] defines an isomorphism of commutative monoidal preorders, the inverse of which [0, ∞] → [0, 1] is the map a ↦ exp(−a)"; the two categories "have the same information, but the first emphasizes the probabilistic point of view while the second gives a geometric picture"; likely continuations are close, texts that do not extend one another are "infinitely far apart" [C, S6].
  - Gaubert–Vlassopoulos 2024: "Changing the view point from probabilities to -log probabilities" [C, S7].
- **Correction for the plan:** the minus-log step is already in the 2021 paper (§5) and in Pavlovic 2012, not first in Gaubert and Vlassopoulos. The base of the logarithm does not matter (Pavlovic uses 2, BTV the natural log). Orientation flips: in [0, 1] the unit is 1 and bigger is closer; in [0, ∞] the unit is 0 and smaller is closer.

---

## 6. A line for the Lawvere page (backed above)

Proposed, for the body and Key works: "In 'Metric spaces, generalized logic, and closed categories' (1973) Lawvere showed that a metric space can be regarded as a category whose hom-values are distances, the triangle inequality serving as composition, so that general category theory yields much of metric-space theory; he dropped symmetry and finiteness as unneeded. In 'Taking categories seriously' (1986) he carried this further, calling Isbell conjugation 'an extremely fundamental construction in enriched category theory' and the first step toward the duality between space and quantity." Key works: the 1973 paper (*Rendiconti del Seminario Matematico e Fisico di Milano* 43; *Reprints in TAC* 1, 2002) and the 1986 article (*Revista Colombiana de Matemáticas* 20; *Reprints in TAC* 8, 2005). The later use of Isbell's construction for concepts (the nucleus) is afterlife: on the subject page, per the person-page scope; at most a pointer clause.

## 7. Open checks

- The Cauchy-completion passage in the 1973 text itself (pages after p. 142 not read; scanned images).
- Isbell 1960 and 1966 at source: blocked (ams.org verification page, projecteuclid.org bot check).
- How Bradley, Gastaldi and Terilla (*Notices AMS* 71, 2024) name and credit the nucleus: blocked (ams.org 403; the copy at qcpages.qc.cuny.edu reset the connection).
- Willerton's blog post on the nucleus of a profunctor (date, wording): golem.ph.utexas.edu timed out.
- Baez, "Isbell duality", *Notices AMS* (nLab gives 70 (2022); vol. 70 is 2023): blocked; a plain-language source if wanted.
- Pavlovic 2012's conference publication (ICFCA 2012, LNCS) [U]; the arXiv version was read.
- Isbell's tight-span paper, 1964 [U].
- Side note for the Lawvere page's life paragraph: the 1973 paper is signed from the Università di Perugia, which the page's list of positions does not name. Not checked further.

## 8. Placement options

- **A. The enriched piece of the category theory subject**, as planned: values on the arrows (the three systems, from Lawvere's table and the minus-log step); Lawvere 1973; Kelly's book and the origins in a sentence or two (Mac Lane, Bénabou, Eilenberg–Kelly); the enriched Yoneda lemma with the plain gloss; Isbell conjugation and its fixed points under their several names, ending at formal concepts. Detail where the language piece leans on it (Yoneda, the minus-log step, the nucleus); everything else a sentence each.
- **B. Lawvere page:** the line in section 6, two Key works entries. Can go first, as backing.
- **C. Max Kelly person page** (`k/kelly-gm`): a case on importance, as the author of the book and of the closed-categories paper with Eilenberg, and as founder of the Australian school. Collaborative call; the alternative is an external link from the piece.
- **D. Isbell, Pavlovic, Willerton, Leinster:** external links from the piece by default. No person pages proposed; Isbell is the strongest case if the duality becomes a central term on the site.
- **E. Seed and capture:** the exactness point (section 4, last item) goes to the S1a discussion, not to a page.

## 9. Discard list

- The 1973 paper's further results (Lipschitz maps, the Hausdorff metric, convex sets and normed categories, the homotopy and rotations material, the Gromov remarks in the commentary).
- Kelly's Chapters 4–6 (Kan extensions, density, algebras), change of base, universe enlargement; the weak/strong distinction beyond one clause.
- Lawvere 1986, sections 1–5 (dynamical systems, Heyting algebras).
- Willerton's tight spans and semi-tropical modules; Gaubert–Vlassopoulos's polyhedra and Boltzmann approximation (the language piece's business, if anywhere).
- Barr–Kennison–Raphael, Garner's Isbell monad, the higher-categorical Isbell literature.
- Who first defined enriched categories (Bénabou, Maranda, Kelly, Mac Lane): one sentence, no staging.

---

## Sources

- **S1** F. W. Lawvere, "Metric spaces, generalized logic, and closed categories", *Rend. Sem. Mat. Fis. Milano* 43 (1973) 135–166; *Reprints in TAC* 1 (2002), http://www.tac.mta.ca/tac/reprints/articles/1/tr1.pdf. Read: commentary pp. 1–4; original pp. 135–142 (scanned, read as images).
- **S2** G. M. Kelly, *Basic Concepts of Enriched Category Theory* (CUP, LMS LN 64, 1982); *Reprints in TAC* 10 (2005), http://www.tac.mta.ca/tac/reprints/articles/10/tr10.pdf. Read: front matter, Introduction pp. 1–5, §§1.9, 2.4, 3.1, 5.1, 5.5, bibliography.
- **S3** F. W. Lawvere, "Taking categories seriously", *Rev. Colombiana Mat.* 20 (1986) 147–178; *Reprints in TAC* 8 (2005), http://www.tac.mta.ca/tac/reprints/articles/8/tr8.pdf. Read: abstract, footnote, §§6–7, references.
- **S4** D. Pavlovic, "Quantitative Concept Analysis", arXiv:1204.5802v1 (26 April 2012). Read: abstract, §§1–2.1, 3.5, 4.2.
- **S5** S. Willerton, "Tight spans, Isbell completions and semi-tropical modules", arXiv:1302.4370v1; *TAC* 28 no. 22 (2013) 696–732 (abstract page, http://www.tac.mta.ca/tac/volumes/28/22/28-22abs.html). Read: abstract, introduction.
- **S6** T.-D. Bradley, J. Terilla, Y. Vlassopoulos, "An enriched category theory of language: from syntax to semantics", arXiv:2106.07890v2 (2021). Read: introduction, §§2.1–2.2, 3.1, 5.
- **S7** S. Gaubert, Y. Vlassopoulos, "Directed Metric Structures arising in Large Language Models", arXiv:2405.12264v1 (20 May 2024). Read: abstract, introduction, §8 opening, references.
- **S8** nLab, "enriched Yoneda lemma" (revised 2 June 2025).
- **S9** nLab, "Isbell duality" (Idea, References).
- **S10** nLab, "nucleus of a profunctor" (revised 26 October 2023).
- **S11** nLab, "metric on a category" (reached via "Lawvere metric space"; revised 6 June 2026).
- **S12** nLab, "enriched category" (References).
- **S13** nLab, "Max Kelly".
- **S14** MacTutor, "Gregory Maxwell Kelly", https://mathshistory.st-andrews.ac.uk/Biographies/Kelly_Max/.
- **S15** nLab, "John Isbell".

Blocked: ams.org (verification page and 403), projecteuclid.org (bot check), qcpages.qc.cuny.edu (connection reset), golem.ph.utexas.edu (timeout).

---

## Cold check (2026-12-18)

A second researcher re-opened the sources. Every [C] quotation holds; these corrections and additions apply over the note:

- **Willerton, version.** The footnote calling Pavlovic's context "rather different" is only in arXiv v1; the published TAC version has a "Related work" paragraph (Pavlovic, Gutierres and Hofmann, Shen and Zhang) and, under "Further work", "Pavlovic [21] associates a generalized metric space, the nucleus, to each profunctor". Cite the version quoted.
- **Pavlovic** proxet quotation omits "*intensional*" and "[21]": mark the omission. Published in ICFCA 2012, LNAI 7278, 260–277.
- **The name "nucleus".** Pavlovic and Hughes, "The nucleus: Mining concepts from adjunctions", arXiv 2004.07353 (2020): the idea is "familiar, in fact central, in data mining and concept analysis, albeit without a name"; "nuclear" after Grothendieck's nuclear operators [C]. Word test: "nucleus" has an older, distinct sense in locale theory (a closure operator on a frame) [C, nLab; date U]; a clause if the glossary adopts the word.
- **The *Notices* article (2024) on the nucleus** [C, scratchpad copy of uncertain provenance]: objects fixed under the composite are "called the nuclei of the profunctor"; "the Isbell adjunction", with Baez's "a jewel of mathematics"; formal concepts as the 2-valued case; credit: "This idea has been around in certain mathematical circles for about a decade. See [Pav12, Pav21, Wil13, Ell17, Bra20, BTV22]". Baez, "Isbell duality", *Notices* 70 (2023) no. 1, 140–141.
- **Lawvere 1986 pages** are TAC reprint pages: say so. Lawvere's own names: "Cayley-Hausdorff-Yoneda lemma" (2002), "Cayley-Dedekind-Grothendieck-Yoneda embedding" (1986, p. 16). "Yoneda embedding" for 1973 p. 142 is the note's gloss.
- **Lawvere page line, wording.** p. 138 drops all three further Fréchet axioms (symmetry, finite distances, zero distance only between equal points); in 2002 the usual definition "was too hastily fixed". The "generalized logic" point (p. 142, "interlocking adjoints") fits the page's categorical logic or adjointness section.
- **Kelly.** PhD 1957 supervisors S. Wylie and M. G. Barratt (nLab); "under Shaun Wylie" is MacTutor's.
- **Closed:** Isbell's tight-span paper, *Comment. Math. Helv.* 39 (1964) 65–76. Cauchy completeness announced on 1973 p. 141 (the theorem on later pages, unread). **Still open:** Isbell 1960 and 1966 at source; the date of the locale sense of "nucleus".
