# Category theory, "Where it lives now": research note

Purpose: backing for a rewrite of the "Where it lives now" section of the category theory hub (`docs/positioning/subjects/c/ct/index.md`) as a short tour by field, one or two sentences each, in the field's voice. Headline level only. This is a working note, not a site page. Nothing here is a decision.

Marking: **[C]** = checked against a source I opened, named by its key in the Sources list ("via" when the source is secondary). **[U]** = unverified: memory, a search summary, or a source I could not open. Quotations are as found. Machine-learning items are reused from `submissions/category-theory-llms-research.md` § 3 with that note's own marks (its S-keys are prefixed "LLM-").

---

## 0. What the site holds (checked 2026-12-19)

- **The current section** has six lines: mathematics (shared vocabulary; topos theory "gives an alternative foundation for set-theoretic and logical work"); computer science ("Haskell's type system is overtly categorical"; "the natural setting for denotational semantics and program logics"); probability (link); physics (TQFT, categorical quantum mechanics, no names); linguistics (link); philosophy (replace / complement / re-express; structuralism). No machine learning, no applied category theory.
- **Person pages that back a tour:** `lawvere` (ETCS 1964, elementary toposes with Tierney, categorical logic; "the categorical alternative remains a minority position"), `grothendieck` (Toposes section), `mac-lane` (the foundational question; Mac Lane and Moerdijk, *Sheaves in Geometry and Logic*), `eilenberg`. 
- **No page, no mention:** Abramsky, Atiyah, Lurie, Kissinger, Fong, Moggi, Wadler, Hellman, Landry, Marquis, the Topos Institute, *Compositionality*, ACT, Curry–Howard. Mentioned without a page: Baez (probability page, hub, black-holes page), Coecke (external link on the language page), Lambek (external link on the Lawvere page), Awodey (on *What is category theory?*, homotopy type theory paragraph).
- **Collisions:** "Spivak" on the site is Gayatri Spivak (translation theory, deconstruction), not David Spivak. "Scott" in Lambek and Scott is Philip J. Scott, not Dana Scott. The `structuralism` subject is the linguistic and anthropological movement ("meaning as difference"); it does not hold mathematical structuralism and should not be linked for it. `kelly` is George Kelly the psychologist (G. M. Kelly the category theorist is unlinked on the enriched page).
- **Branch pages and anchors to link:** `/positioning/subjects/c/ct/what-is-category-theory/#higher-categories`, `/positioning/subjects/c/ct/enriched-category-theory/`, `/positioning/subjects/c/ct/probability-and-entropy/`, `/positioning/subjects/c/ct/category-theory-of-language/`.

---

## 1. Applied category theory as a field

- **Self-description.** "Applied category theory refers to efforts to transport the ideas of category theory from mathematics to other disciplines in science, engineering, and industry" [C, S1b]. This is the field's own name for itself (word test: the field's term).
- **Conference series.** The 9th International Conference on Applied Category Theory, Tallinn, 6–10 July 2026; previous: Florida (2025), Oxford, Maryland (2023), Strathclyde (2022), Cambridge (2021), MIT (2020), Oxford (2019), Leiden (2018) [C, S1a]. So the series starts in 2018, Leiden. The page prints "Oxford (2023)" for the second Oxford meeting; that meeting is ACT 2024 [C, via LLM-S6, an ACT 2024 paper hosted on the Oxford 2024 site]. An Adjoint School precedes each conference [C, S1a].
- **Topos Institute.** "After ten months of vision setting and community building, David Spivak and Brendan Fong formally incorporated Topos in October 2019"; "Launched in October of 2019 as a nonprofit"; Berkeley headquarters and an Oxford satellite office [C, S2b]. Self-description now: "a mission-driven non-profit research institute" [C, S2a]. A California non-profit plus a separate UK charity, Topos Research UK [C, S2c]. Fong is CEO, Spivak Senior Scientist; John Baez and Dana Scott are among the senior advisors [C, S2d]. No 2018 founding date was found; do not state one.
- **The textbook.** Fong and Spivak, *An Invitation to Applied Category Theory: Seven Sketches in Compositionality*, Cambridge University Press, published online 5 July 2019 (print 18 July 2019) [C, S3]; preprint "Seven Sketches in Compositionality: An Invitation to Applied Category Theory", arXiv 1803.05316 (2018) [C, S4]. The abstract: "each pairing an evocative application, such as databases, electric circuits, or dynamical systems, with the exploration of a categorical structure, such as adjoint functors, enriched categories, or toposes" [C, S4]. The seven chapters: orders and adjunctions (generative effects); resources (monoidal preorders and enrichment); databases; co-design (profunctors and monoidal categories); signal flow graphs; circuits (hypergraph categories and operads); logic of behaviour (sheaves, toposes, languages) [C, S4, table of contents]. Chapter 2 is the natural link to the enriched page.
- **The journal.** *Compositionality*: "a diamond open-access journal for research using compositional ideas, most notably of a category-theoretic origin, in any discipline"; "Compositionality describes and quantifies how complex things can be assembled out of simpler parts"; example areas "mathematics, computation, logic, physics, chemistry, engineering, linguistics, and cognition"; "Our first issue was published, under ISSN 2631-4444, in December 2019" [C, S5].
- **Applications named by the field.** Databases, circuits, dynamical systems, co-design, signal flow graphs (S4). Epidemiology: Baez, Li, Libkind, Osgood and Patterson, "Compositional Modeling with Stock and Flow Diagrams" (ACT 2022), a package in the AlgebraicJulia ecosystem, demonstrated on "a simplified version of a COVID-19 model used in Canada" [C, S6]. Biochemistry: a 2026 *Compositionality* paper gives a categorical formalism (structured cospans, a symmetric monoidal double category) for a standard graphical notation of biochemical reaction networks [C, S5]. Chemistry and reaction networks in general (Baez and Pollard 2017) [U].
- **Word test, "compositionality".** The journal's sense ("how complex things can be assembled out of simpler parts", any discipline) is broader than the principle of compositionality on the site's formal-languages page and the Fodor page (the meaning of a whole from its parts and their mode of combination). Same word, two scopes; a tour sentence should quote the journal's sense or avoid the word.

## 2. Physics

- **Topological quantum field theory.** Atiyah, "Topological quantum field theory", *Publications Mathématiques de l'IHÉS* 68 (1988), pp. 175–186 [C, S7]. He frames the axioms by comparison with homology theories, which "we can describe ... as a functor"; his theories differ in that "the homotopy axiom is strengthened by replacing cylinders with general cobordisms" and "the additive axiom is replaced by a multiplicative axiom"; axiom (1) is that "Z is functorial with respect to orientation preserving diffeomorphisms" [C, S7]. He credits Witten's ideas and Segal's parallel axioms for conformal field theory [C, S7]. Reading a TQFT as a symmetric monoidal functor from a cobordism category to vector spaces is the later standard phrasing, not Atiyah's sentence [U as to who first put it so].
- **The cobordism hypothesis.** Baez and Dolan, "Higher-dimensional Algebra and Topological Quantum Field Theory" (arXiv q-alg/9503002, March 1995; *J. Math. Phys.*, DOI 10.1063/1.531236): they "propose a description of n-dimensional unitary extended TQFTs as weak n-functors from the 'free stable weak n-category with duals on one object' to the n-category of 'n-Hilbert spaces'" [C, S8]. Lurie, "On the Classification of Topological Field Theories" (arXiv 0905.0465, May 2009): "an informal sketch of a proof of the Baez-Dolan cobordism hypothesis" [C, S9]. The "informal sketch" is Lurie's own wording; keep it.
- **Categorical quantum mechanics.** Abramsky and Coecke, "A categorical semantics of quantum protocols" (arXiv quant-ph/0402130, February 2004; LICS 2004, pp. 415–425 [C via S11 bibliography]): "recasting the standard axiomatic presentation of quantum mechanics, due to von Neumann, at a more abstract level, of compact closed categories with biproducts"; teleportation, logic-gate teleportation and entanglement swapping "captured at this abstract level"; "there emerge 'scalars' and a 'Born rule'" [C, S10].
- **ZX-calculus.** Coecke and Duncan, "Interacting Quantum Observables: Categorical Algebra and Diagrammatics" (arXiv 0906.4725; *New Journal of Physics* 13, 043016, 2011): "an intuitive and universal graphical calculus for multi-qubit systems, the ZX-calculus", and an axiomatisation of complementarity "in terms of dagger symmetric monoidal categories" [C, S10b]. An earlier conference version, "Interacting quantum observables", ICALP 2008 [C via S11 bibliography, which numbers it "37th"; ICALP 2008 was the 35th, U; the year is enough].
- **Textbook.** Coecke and Kissinger, *Picturing Quantum Processes: A First Course in Quantum Theory and Diagrammatic Reasoning*, Cambridge University Press, 2017 (print 16 March, online 30 March) [C, S11]. Publisher's blurb: "This entirely diagrammatic presentation of quantum theory represents the culmination of ten years of research" [C, S11] (promotional; not for quoting).
- **SEP framing**, for the physics line's register: category theory "is also applied to mathematical physics"; physics "employs higher-dimensional category theory ... to study the so-called 'quantum groups' and quantum field theory (Majid 1995, Baez & Dolan 2001 ...)" [C, S12 §1, §2].
- The current sentence ("monoidal and higher categories appear in topological quantum field theory and in categorical formulations of quantum mechanics") is accurate; it lacks names and years.

## 3. Mathematics, logic and computer science

- **Mathematics.** SEP: "Category theory is now a common tool in the mathematician's toolbox"; "Contemporary mathematical fields would not be what they are without category theory, for instance algebraic topology, homological algebra, homotopy theory and homotopical algebra, representation theory, arithmetic geometry and algebraic geometry" [C, S12 §3]. The current "shared vocabulary across algebra, topology, geometry, and logic" is fair but flat.
- **Toposes.** SEP: "an elementary topos can be thought of as a categorical theory of sets. But it is also a generalized topological space, thus providing a direct connection between logic and geometry"; Lawvere and Tierney's elementary axiomatisation "gave impetus to its attaining foundational status" [C, S12 §2]. The current gloss ("categories that behave like the category of sets") gives only the first half; the Grothendieck page gives only the second ("behaves like the category of sheaves on a topological space"). A tour sentence should carry both. "Alternative foundation for set-theoretic and logical work" is vague; the Lawvere page already backs "has not displaced set theory as the working foundation ... a minority position".
- **Categorical logic.** SEP: Lawvere "showed that the quantifiers and the comprehension schemes could be captured as adjoint functors" and "characterized Cartesian closed categories and showed their connections to logical systems"; "Lambek (1968, 1969, 1972) described categories in terms of deductive systems"; "categorical logic, the study of logic by categorical means, has been under way for about 40 years now and still vigorous" [C, S12 §2, §3]. Lambek and Scott, *Introduction to Higher Order Categorical Logic*, Cambridge Studies in Advanced Mathematics 7, Cambridge University Press, first published 1986, paperback with corrections 1988 [C, S13, copyright page]; authors "J. Lambek, McGill University; P. J. Scott, University of Ottawa" [C, S13]. Its division (Part I typed lambda calculi and cartesian closed categories; Part II type theories and toposes) [U, search summary].
- **Curry–Howard–Lambek.** Wikipedia: Lambek "showed in the early 1970s that the proofs of intuitionistic propositional logic and the combinators of typed combinatory logic share a common equational theory, the theory of cartesian closed categories"; "The expression Curry–Howard–Lambek correspondence is now used by some people" (tagged "by whom?"); and Lambek's is "a correspondence of equational theories", not a syntactic identity as Curry's and Howard's are [C, S14]. Fair to name it with "sometimes called"; not as a settled name.
- **Haskell.** "Overtly categorical" for Haskell's *type system* overstates. Haskell's own account: monads "were not in the original Haskell design, because when Haskell was born a 'monad' was an obscure feature of category theory"; "In 1989, Eugenio Moggi published at LICS a paper on the use of monads from category theory to describe features of programming languages"; "Moggi used monads to modularise the structure of a denotational semantics"; "Wadler recognised that the technique ... could be fruitfully applied to structure other functional programs (Wadler, 1992a; Wadler, 1992b)"; Haskell 1.3 (May 1996): "Monadic I/O made its first appearance" [C, S15, Hudak, Hughes, Peyton Jones and Wadler, HOPL III, 2007]. References as given there: Moggi 1991, "Notions of computation and monads", *Information and Computation* 93:55–92; Wadler 1992a "Comprehending monads", 1992b "The essence of functional programming" (POPL '92) [C via S15]. The library today: "The Monad class defines the basic operations over a monad, a concept from a branch of mathematics known as category theory. From the perspective of a Haskell programmer, however, it is best to think of a monad as an abstract datatype of actions" [C, S16]. That pair of sentences is the fair headline: the vocabulary and the laws are categorical; the language does not ask programmers to think categorically.
- **Denotational semantics.** SEP: "In theoretical computer science, category theory is now firmly rooted, and contributes, among other things, to the development of new logical systems and to the semantics of programming" [C, S12 §2]. "The natural setting for denotational semantics" goes beyond this; denotational semantics began with Scott and Strachey's domain theory, which is order-theoretic [U, memory]. Moggi's monads are the checked link between the two (S15). Suggest SEP's wording.

## 4. Philosophy

- **The foundational question.** SEP (Jean-Pierre Marquis, substantive revision 29 August 2019): "it remains to be seen whether category theory should be 'on the same plane,' so to speak, as set theory, whether it should be taken as a serious alternative to set theory as a foundation for mathematics, or whether it is foundational in a different sense altogether"; against: "Feferman 1977, Bell 1981, and Hellman 2003"; replies to Hellman: "McLarty 2004 and Awodey 2004"; the state of the debate: "it seems that the community no longer question the logical and the conceptual autonomy of these approaches ... The main issue seems to be whether one can provide a philosophically satisfying justification for one of those framework[s]" [C, S12 §3].
- **Structuralism.** SEP: "It is hard to resist the temptation to think that category theory embodies a form of structuralism"; "One of the standard objections ... is that if objects are thought of as structures and only as abstract structures ... then it is impossible to locate them within the mathematical universe (See Hellman 2003 for a standard formulation of the objection ...)" [C, S12 §3]. Titles [C, S12 bibliography]: Hellman, "Does Category Theory Provide a Framework for Mathematical Structuralism?", *Philosophia Mathematica* 11 (2003); Awodey, "An Answer to Hellman's Question: Does Category Theory Provide a Framework for Mathematical Structuralism", *Philosophia Mathematica* 12 (2004); McLarty, "Exploring Categorical Structuralism", *Philosophia Mathematica* 12 (2004); Landry and Marquis, "Categories in Context: Historical, Foundational and Philosophical", *Philosophia Mathematica* 13 (2005).
- **Verdict on the current sentence.** Fair: "replace, complement, or merely re-express" tracks SEP's three options. It names no one; the field's own dispute has named sides (Hellman against; Awodey and McLarty replying), and SEP's reading of where it now stands (autonomy granted, justification the open question) is a headline worth one clause, attributed.
- Awodey's own structuralist reading of univalence is already on *What is category theory?*; the tour need not repeat it.

## 5. Machine learning (reused, LLM note § 3.1)

- Fong, Spivak and Tuyéras, "Backprop as Functor" (LICS 2019): gradient descent "defines a monoidal functor from a category of parametrised functions to this category of update rules" [C, LLM-S9 1711.10455 abs].
- Cruttwell, Gavranović, Ghani, Wilson and Zanasi (2021): "a categorical semantics of gradient-based machine learning algorithms in terms of lenses, parametrised maps, and reverse derivative categories" [C, LLM-S9 2103.01931 abs].
- Gavranović and others, "Position: Categorical Deep Learning is an Algebraic Theory of All Architectures" (ICML 2024): "the universal algebra of monads valued in a 2-category of parametric maps" [C, LLM-S9 2402.15332 abs]. A position paper; say so.

---

## 6. Draft of the section

Neutral, field voice. Person pages linked only where they exist and the sentence says something about their work; branch pages linked by field.

> ## Where it lives now
>
> Category theory is now a common tool across mathematics and theoretical computer science, and is applied well beyond them.
>
> **Mathematics.** Algebraic topology, homological algebra and algebraic geometry are written in its language. Toposes, introduced by [Grothendieck](/positioning/persons/g/grothendieck/) in algebraic geometry and axiomatised by [Lawvere](/positioning/persons/l/lawvere/) and Myles Tierney around 1970, behave both like universes of sets and like generalised spaces; with Lawvere's axioms for the category of sets (1964) they give category-theoretic foundations for mathematics, an alternative that has not displaced set theory as the working foundation. For arrows between arrows and homotopy type theory, see [higher categories](/positioning/subjects/c/ct/what-is-category-theory/#higher-categories).
>
> **Logic and computer science.** Logical operations become categorical constructions, the quantifiers as adjoint functors (Lawvere); Joachim Lambek showed that typed lambda calculus and intuitionistic proofs share the equational theory of cartesian closed categories, a link sometimes called the Curry–Howard–Lambek correspondence, and treated categorical logic at book length with Philip Scott (1986). Eugenio Moggi used monads to structure the semantics of programming languages (1989, 1991), Philip Wadler carried them into functional programs, and Haskell has used them for input and output since 1996; its library calls the monad "a concept from a branch of mathematics known as category theory", adding that a programmer had best "think of a monad as an abstract datatype of actions".
>
> **Probability and statistics.** Random processes as arrows, Markov categories, and entropy characterised from the arrows: see [probability and entropy](/positioning/subjects/c/ct/probability-and-entropy/).
>
> **Physics.** Michael Atiyah axiomatised topological quantum field theories in 1988 on the model of homology theories, which he describes as functors, with cobordisms in place of cylinders; John Baez and James Dolan proposed (1995) that extended theories are higher functors, the cobordism hypothesis, of which Jacob Lurie gave "an informal sketch of a proof" (2009). Samson Abramsky and Bob Coecke recast quantum mechanics in 2004 "at a more abstract level, of compact closed categories with biproducts", which led to the ZX-calculus for qubits (Coecke and Ross Duncan) and the diagrammatic textbook *Picturing Quantum Processes* (Coecke and Aleks Kissinger, 2017).
>
> **Machine learning.** Backpropagation has been described as a functor (Fong, Spivak and Tuyéras, 2019) and gradient-based learning in terms of lenses and parametrised maps (2021); a 2024 position paper proposes monads valued in a 2-category of parametric maps as one theory of network architectures.
>
> **Language.** Grammar as a calculus of types, meaning composed along a grammar, and structure from text statistics: see [category theory of language](/positioning/subjects/c/ct/category-theory-of-language/).
>
> **Applied category theory.** The field's name for efforts "to transport the ideas of category theory from mathematics to other disciplines in science, engineering, and industry" has an annual conference (since Leiden, 2018), the journal *Compositionality* (from 2019), the Topos Institute (founded by Brendan Fong and David Spivak in Berkeley, 2019), and Fong and Spivak's textbook *An Invitation to Applied Category Theory: Seven Sketches in Compositionality* (2019), which pairs databases, co-design and electric circuits with categorical structures such as [enrichment](/positioning/subjects/c/ct/enriched-category-theory/) and toposes. Its models include epidemiological stock-and-flow models and biochemical reaction networks.
>
> **Philosophy.** Whether category theory is an alternative to set theory as a foundation, "or whether it is foundational in a different sense altogether", is still asked; the *Stanford Encyclopedia* finds the autonomy of categorical foundations no longer questioned and their philosophical justification the open issue. Whether category theory gives a framework for mathematical structuralism is disputed: Geoffrey Hellman (2003) objected that purely structural objects cannot be located, and Steve Awodey and Colin McLarty replied (2004).

Notes on the draft:
- About two sentences per field; the physics and computer science entries are the longest and can be cut to one sentence each if the hub should stay lighter (drop the Haskell quotation, or drop Lurie).
- "Around 1970" for elementary toposes follows the Lawvere page ("1970, with Myles Tierney"); SEP cites "Lawvere and Tierney's (1972)". Both stand (talk 1970, paper 1972); "around 1970" avoids staging it.
- The two quotations in Philosophy are SEP's; attribute as "the *Stanford Encyclopedia*" (done for the second; the first can carry the same attribution if a reviewer wants it).
- No person page is proposed; all names except Grothendieck and Lawvere stay unlinked or external. If external links are wanted: Wikipedia for Atiyah, Baez, Abramsky, Coecke, Lurie, Moggi, Wadler, Lambek, Awodey, Hellman.
- Backing: everything stated is on this subject page itself (a subject page is primary); the two person links are backed by the Lawvere and Grothendieck pages as they stand. Nothing needs to flow down first.

## 7. Open checks

1. Lambek and Scott, the book's division into parts [U, search summary]: the draft avoids it; open the table of contents if a page wants it.
2. Who first phrased a TQFT as a symmetric monoidal functor out of a cobordism category [U]: the draft keeps to Atiyah's own framing and avoids the question.
3. Chemistry beyond the 2026 SBGN paper (Baez and Pollard, reaction networks, 2017) [U]; the draft says "biochemical reaction networks" on the checked paper only.
4. Denotational semantics' origin in Scott–Strachey domain theory [U, memory]; the draft does not use it.
5. Topos Institute's UK branch and ARIA funding [U in the LLM note]; the draft does not use it.

Blocked or unreachable this round: ncatlab.org (as before); Wikipedia has no "Topos Institute" article; Cambridge's catalogue page for Lambek and Scott returned an error (the copyright page on assets.cambridge.org was read instead).

## 8. Discard list

- The Symbolica story and Baez's "Category Theorists in AI" (LLM note, [U]); one clause at most anywhere, not in a tour.
- Coecke's move from Quantinuum and his new company (Wikipedia only).
- Topos Institute funders, staff, strategic plan.
- ACT Adjoint School, SYCO, the conference venue list.
- Galois's "equations over the category of complete partial orders" (S15): a company's self-description inside the Haskell history.
- The ICALP edition number for the 2008 ZX paper.
- Publisher blurbs and endorsements on the two Cambridge pages.
- Synthetic differential geometry and the effective topos: already on the Lawvere page or below headline for a tour.

---

## Sources

- **S1a.** appliedcategorytheory.org, home page (ACT 2026 and past events), opened 2026-12-19: https://www.appliedcategorytheory.org/
- **S1b.** appliedcategorytheory.org, "What is applied category theory?": https://www.appliedcategorytheory.org/what-is-applied-category-theory/
- **S2a.** Topos Institute home page: https://topos.institute/
- **S2b.** Topos Institute, *Spring 2021 Report* (PDF), pp. 1–2: https://topos.institute/files/reports/spring_2021_report.pdf
- **S2c.** Topos Institute, Legal information: https://topos.institute/legal/
- **S2d.** Topos Institute, Team: https://topos.institute/team/
- **S3.** Cambridge Core, *An Invitation to Applied Category Theory* (publication data): https://www.cambridge.org/core/books/an-invitation-to-applied-category-theory/D4C5E5C2B019B2F9B8CE9A4E9E84D6BC
- **S4.** arXiv 1803.05316, abstract page and PDF table of contents.
- **S5.** *Compositionality*, home page with recent articles: https://compositionality.episciences.org/
- **S6.** arXiv 2205.08373 (stock and flow diagrams), abstract page.
- **S7.** Atiyah 1988, Numdam record and PDF, pp. 177–179: http://www.numdam.org/item/PMIHES_1988__68__175_0/
- **S8.** arXiv q-alg/9503002, abstract page.
- **S9.** arXiv 0905.0465, abstract page.
- **S10.** arXiv quant-ph/0402130, abstract page. **S10b.** arXiv 0906.4725, abstract page (with related DOI).
- **S11.** Cambridge Core, *Picturing Quantum Processes* (publication data, blurb, bibliography): https://www.cambridge.org/core/books/picturing-quantum-processes/1119568B3101F3A685BE832FEEC53E52
- **S12.** Jean-Pierre Marquis, "Category Theory", *Stanford Encyclopedia of Philosophy* (first published 1996, substantive revision 29 August 2019), §§1–3 and bibliography: https://plato.stanford.edu/entries/category-theory/
- **S13.** Cambridge University Press, copyright information for Lambek and Scott (PDF, title and copyright pages): https://assets.cambridge.org/97805213/56534/copyright/9780521356534_copyright_info.pdf
- **S14.** English Wikipedia, "Curry–Howard correspondence", § Curry–Howard–Lambek correspondence, as opened 2026-12-19.
- **S15.** Hudak, Hughes, Peyton Jones and Wadler, "A History of Haskell: Being Lazy With Class" (HOPL III, 2007), §§ 3, 7.2–7.3 and references: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/07/history.pdf
- **S16.** Haskell `base` documentation, Control.Monad, class Monad: https://hackage.haskell.org/package/base/docs/Control-Monad.html
- **LLM-S6, LLM-S9.** As listed in `submissions/category-theory-llms-research.md`.
