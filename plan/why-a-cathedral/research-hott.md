# Homotopy type theory and univalence: research note

Purpose: to check, claim by claim, section S8 of the capture `why-a-cathedral-1.md` ("Homotopy type theory, and the order of the climb"), for the paragraph on homotopy type theory in the higher-categories piece of the category theory subject (plan, sections 1 and 2.1). This is a working note, not a site page. Nothing here is a decision.

Marking: **[C]** = checked against a source I opened, named by its key in the Sources list (with "via" when the source is secondary). **[U]** = unverified: memory, a search summary, or a source I could not open. The capture's own [A]/[S] marks are not repeated here.

---

## 0. What the site holds (checked 2026-12-18)

- **Category theory subject** (`docs/positioning/subjects/c/ct/index.md`, line 32): one paragraph on higher categories, ending "Higher category theory is now a substantial subfield in its own right, central to homotopy type theory and to recent foundational programmes." It is the only mention of homotopy type theory on the site. Line 42 mentions higher categories in topological quantum field theory.
- **Seed page** *When category theory and the seed meet* (`docs/seed/category-theory.md`): 2-categories, n-categories and ∞-categories as the climb, with P3 read as 2-categorical. No homotopy type theory.
- **Tools A–Z, category theory** (`docs/tools/a-z/c/category-theory/index.md`): "Level-climbing" names higher categories.
- **Formal languages** (`docs/language/types/formal/`): names "type theory" in a list, nothing more.
- **Not on the site:** univalence, Voevodsky, Awodey, Warren, Martin-Löf, Curry–Howard, Lean (the proof assistant), mathlib, Buzzard, Lurie, cubical type theory, Agda, Coq, groupoids, *Pursuing Stacks*. Every "Lean" hit is the verb or a place name (McLean).
- **Person pages that touch this:** Grothendieck (`grothendieck`; EGA listed, nothing on his use of "canonical"), Lawvere, Mac Lane, Eilenberg. Slug traps: `kelly` is George Kelly, the psychologist, not Max Kelly; `bradley` is F. H. Bradley. No page exists for Voevodsky, Awodey, Lurie, Buzzard, Coquand or Martin-Löf.

---

## 1. S8, claim by claim

### "What it is"

1. **Set-theoretic foundations make equality strict, while mathematicians work "up to isomorphism".** *Holds.* The HoTT book: univalence "implies, in particular, that isomorphic structures can be identified, a principle that mathematicians have been happily using on workdays, despite its incompatibility with the 'official' doctrines of conventional foundations"; mathematicians identify isomorphic structures "by 'abuse of notation', or some other informal device" [C, S1, Introduction pp. 1, 5].
2. **In Martin-Löf type theory (1970s), "a equals b" is itself a type, whose members are the ways of identifying a with b.** *Holds.* Martin-Löf's "predicative" type theory, "now usually called dependent, constructive, intuitionistic, or simply Martin-Löf type theory", is the system the book builds on; the identity type is credited to [ML75] (Logic Colloquium '73, published 1975) [C, S1, Introduction p. 2; Chapter 1 notes and bibliography]. For each type A there is "a (formerly somewhat mysterious) type Id_A of identifications of two objects of A" [C, S1, p. 4]. The book's word is "identification"; "path" is the homotopy reading.
3. **Voevodsky, and independently Awodey and Warren (about 2006–2009), read this geometrically: a type is a space, an identification a path, and so on up.** *Holds, with one name to add.* The book: "The idea of homotopy type theory arose around 2006 in independent work by Awodey and Warren [AW09] and Voevodsky [Voe06], but it was inspired by Hofmann and Streicher's earlier groupoid interpretation [HS98]" [C, S1, p. 4]. Dates of the papers: Voevodsky's "A very short note on the homotopy λ-calculus" (2006); Awodey and Warren, "Homotopy theoretic models of identity types", arXiv September 2007, *Math. Proc. Cambridge Philos. Soc.* 146 (2009), 45–55, whose abstract shows "that a form of intensional type theory is valid in any Quillen model category, generalizing the Hofmann-Streicher groupoid model" [C, S1 bibliography; S2]. Hofmann and Streicher's groupoid interpretation was given at Venice 1995, published 1998 [C, S1 bibliography]. Voevodsky constructed the interpretation in Kan simplicial sets and "recognized that this interpretation satisfied a further crucial property which he dubbed univalence" [C, S1, p. 4]; the year 2009 for the univalent model and "2006 to 2009" for the main ideas of univalent foundations are Wikipedia's [C, via S3; Voevodsky's own account, S15, blocked]. The book adds that the reading treats types as ∞-groupoids, and that "space" and "path" are convenient words with only homotopical, not topological, meaning [C, S1, p. 3].
4. **Sameness has structure: two things can be the same in several ways, and the ways can be compared.** *Holds.* "The different ways in which such identifications may be made themselves form a structure that one can (and should!) take into account" [C, S1, p. 5].
5. **Univalence: equivalence is equivalent to identity.** *Holds; the book's own statement is "Univalence Axiom: (A = B) ≃ (A ≃ B)", "In other words, identity is equivalent to equivalence"* [C, S1, p. 4]. Add the book's caution, which matters for how a page words it: "equivalent types are identical" is "somewhat misleading", since univalence does not collapse equivalence into identity: it "is about expanding the notion of identity so as to coincide with the (unchanged) notion of equivalence" [C, S1, p. 5]. Strictly, the axiom is about types in a universe; for structures it follows (the book applies it to structures in Chapter 9) [C, S1, p. 1 and §9; Chapter 9 not read in detail].
6. **Whatever holds of one structure holds of any equivalent one; nothing can be said that tells them apart.** *Holds:* "every property or construction involving one also applies to the other … properties and constructions can be systematically transported along it" [C, S1, p. 5].
7. **"Structuralism in the foundation."** *Holds as a reading, Awodey's, and should be attributed.* Awodey states a "Principle of Structuralism: Isomorphic objects are identical" and says univalence "gives the new system of foundations a distinctly structural character" [C, S4, abstract and §1]. Wikipedia: univalent foundations "are compatible with structuralism, if an appropriate (i.e., categorical) notion of mathematical structure is adopted" [C, via S3]. Reception, not the axiom's content.
8. **Standard text: *Homotopy Type Theory: Univalent Foundations of Mathematics* (Institute for Advanced Study, 2013).** *Holds.* Author: The Univalent Foundations Program; "© 2013"; freely available under CC BY-SA 3.0 [C, S1, title page]. It came out of the IAS Special Year on Univalent Foundations, 2012–13, "organized by Steve Awodey, Thierry Coquand, and Vladimir Voevodsky" [C, S1, front matter]. The copy opened is "first-edition-82-g578b85c", a corrected printing of the first edition.

### "Why it fits"

9. **"Yoneda completed", "up made exact", "sameness shown, not given", "close to 'is like'".** SPLectrum readings, not checkable claims. One fact that bears on them: with univalence, "every fully faithful and essentially surjective functor is an equivalence of categories" is "just true", where in set theory it is equivalent to the axiom of choice [C, S1, p. 10]. A clean example for a category theory page.
10. **Proofs are procedures (Curry–Howard): to prove is to construct.** *Holds, in the book's words:* "propositions as types"; "proving 'A' means exhibiting an element of it" [C, S1, pp. 8–9]. The book credits the idea to de Bruijn, Howard (formulae-as-types, 1980) and Tait among others [C, S1, Chapter 1 notes]. "Curry–Howard" is the common name, not the book's [C, S1: the book does not use it].
11. **A minority foundation.** *Not found in that form.* The book calls homotopy type theory "a young field" and univalent foundations "very much a work in progress", and hopes it "will eventually become a viable alternative to set theory" [C, S1, p. 1]. The mathlib paper calls contemporary mathematics "resolutely classical" [C, S7]. That it is a minority choice among working mathematicians and formalisers is plausible but [U]; word it as "young", from the book.
12. **Univalence has computational content only in cubical type theory (Cohen, Coquand, Huber, Mörtberg, about 2015–2018).** *Correct to drop "only".* Added as an axiom, univalence breaks canonicity (a closed term of type ℕ need not reduce to a numeral); Voevodsky posed the "constructivity" of univalence as an open problem [C, S1, pp. 11–12]. Cohen, Coquand, Huber and Mörtberg's cubical type theory makes univalence a theorem: "Voevodsky's univalence axiom is provable in this system" [C, S10, abstract]; arXiv November 2016, in the TYPES 2015 post-proceedings, cited as 2018, with a prototype implementation, cubicaltt, from 2015 [C, S10; S11 citations]. Cubical Agda (Vezzosi, Mörtberg, Abel, ICFP 2019) builds it into a proof assistant, "giving computational meaning to Homotopy Type Theory and Univalent Foundations, in particular to the univalence axiom and higher inductive types" [C, S11; Agda manual, "Cubical"]. Other cubical variants and non-cubical approaches exist [U]; "only" is not supported by anything opened.
13. **It goes up only, with no weight, probability or time.** A SPLectrum reading. True of the system the book presents, which has no enrichment [C, S1, by its contents]; whether directed or quantitative variants exist was not researched [U].

### "If Lean had univalence"

14. **Lean's equality is proof-irrelevant, one way to be equal.** *Holds.* Lean 4 reference: propositions have "Definitional proof irrelevance: Any two proofs of the same proposition are completely interchangeable" [C, S5, §4.2]; and "Because of definitional proof irrelevance, propositional equality proofs are unique: two mathematical objects cannot be equal in different ways" (theorem `Eq.unique`), with Streicher's axiom K also a consequence [C, S5, §20.4.1].
15. **Univalence contradicts that: true/false is equivalent to itself in two ways, by identity and by swapping, which univalence makes two identities.** *Holds.* The book's Example 3.1.9: the swap on the two-element type gives, by univalence, a path from the type to itself that is not the trivial one, so "the universe U is not a set" [C, S1, §3.1]. Put beside S5's `Eq.unique`, that is a contradiction; the step is mine, from two opened sources. Directly: Ebner's port of the HoTT library to Lean 3 says "the Lean 3 kernel is inconsistent with univalence" (through singleton elimination of `Prop`-valued equality into `Type`) [C, S9b].
16. **Not an addition but a rebuild.** *Holds in substance.* Lean 2 needed a separate kernel mode: "The standard mode is for proof irrelevant reasoning … Since this is incompatible with homotopy type theory, a second HoTT mode was added, where proof irrelevance is not present" [C, S8, §1]. The Lean 3 workaround used a restricted fragment (no singleton elimination, univalence as an axiom) instead of a new kernel [C, S9b]. So: a different kernel, or a fenced-off fragment of the existing one.
17. **Lean 2 had an experimental homotopy type theory mode, dropped in Lean 3.** *Holds; drop "experimental" (no source uses it).* "Due to certain design decisions, such as proof erasure in the virtual machine and a function definition package which requires axiom K, the homotopy type theory mode is currently not supported in Lean 3", and the HoTT library stayed in Lean 2 [C, S8, §1]. The Lean 2 snapshot repository exists "because this version has special support for Homotopy Type Theory" [C, S9a]. In 2021 van Doorn said on the Lean Zulip that HoTT had been abandoned in Lean [U, search summary]. Lean 4 has no HoTT mode [U]; whether any Lean 4 HoTT library exists was not checked.
18. **Gained: transport for free; isomorphic structures equal; homotopy theory done directly.** *Holds.* Transport: claim 6. Higher inductive types give "direct, logical descriptions of some of the basic spaces and constructions of homotopy theory: spheres, cylinders, truncations, localizations", and the book's Chapter 8 does "synthetic" homotopy theory without LEM or choice [C, S1, pp. 1, 10].
19. **Gained: the mathematician's informal "equal" for "canonically isomorphic" made correct (Buzzard has written on Grothendieck's use of equality).** *Correct: Buzzard says the opposite.* "The set-theoretic definition is too strong (Cauchy reals and Dedekind reals are certainly not equal as sets) and the homotopy type theoretic definition is too weak (things can be equal in more than one way, in contrast to Grothendieck's usage of the term)" [C, S12, §2]. In his account the mathematician's "equal" for "canonically isomorphic" has not been captured by any formal "=", set-theoretic or homotopy-type-theoretic, and "canonical" has "no formal" definition [C, S12, Overview and §2]. What univalence does give is the identification of isomorphic structures with transport (claims 1, 6); it does not single out the canonical isomorphism. See §2 below for the headline.
20. **Lost: global choice (an operator picking an element from any non-empty type contradicts univalence), on which mathlib's classical style rests.** *Holds, with one limit to add.* The book: "there can be no Hilbert-style 'choice operator' which selects an element of every nonempty type", since under univalence every function on types must be natural with respect to equivalences (Remark 3.2.5); double negation and excluded middle for *all* types are inconsistent with univalence (Theorem 3.2.2, Corollary 3.2.7) [C, S1, §3.2]. Lean's `Classical.choice : Nonempty α → α` is such an operator [C, S6, ch. 12]; mathlib "primarily deals in classical mathematics" and uses choice to make every proposition decidable [C, S7, §§2, 4]. **The limit:** excluded middle and choice for mere propositions and sets (the book's LEM₋₁, AC₋₁) are consistent with univalence and can be assumed; only the versions for all types are not [C, S1, p. 9 and §3.4]. So what is lost is the global picking operator and the "all types" forms, not classical reasoning as such.
21. **Lost: speed and computation; familiarity.** Computation: *holds* for univalence as an axiom (canonicity lost; claim 12); Lean's own classical choice also has no computational content and must be marked `noncomputable` [C, S6, ch. 12]. Speed and familiarity: [U], not checked.
22. **Reading: Lean chose the strict "is"; what univalence must give up is picking one representative among equals, like P4's none privileged in principle.** A SPLectrum reading. The factual base holds: claims 14 and 20 (a choice operator would have to be invariant under all self-equivalences, which is impossible) [C, S1, p. 9 and §3.2].

### The order of the climb

23. The three steps and the Indra comparison are the author's plan and a pointer to an existing note; nothing to check here.

---

## 2. Headlines for the remaining questions

- **Buzzard, "Grothendieck's use of equality"** (arXiv 2405.10387, May 2024; from a 2022 talk at the conference "Grothendieck, a Multifarious Giant") [C, S12]. Headline: mathematicians, following Grothendieck, write "=" for "canonically isomorphic"; "canonique" appears "hundreds of times in EGA1, with no definition ever supplied", for instance R[1/f] = R[1/g] (EGA I, 1.3.3), where "Lean would argue that he was confusing = and ≅". Of three slogans about objects characterised up to unique isomorphism, Buzzard argues "the first assertion above is false, the second is dangerous, and the third is meaningless". He does not say the literature is wrong; the holes "can be filled in", but formalising (Lean, mathlib) sometimes needs new mathematics to fill them [C, S12, Overview, §§2, 6, 9]. One sentence on a page: formalisation shows that working mathematicians' "equal" is neither set-theoretic equality nor univalent identity.
- **Higher categories, one line** [C, S13 for the abstract; rest U]: Jacob Lurie's *Higher Topos Theory* (arXiv 2006, book 2009 [U]) is the standard general introduction to ∞-categories in the quasicategory formalism, with *Higher Algebra* [U] after it. Types in homotopy type theory are ∞-groupoids, the case of ∞-categories where every arrow is invertible [C, S1, p. 3, for ∞-groupoids; the "invertible" gloss is standard, U].

---

## 3. Open checks

- Voevodsky's own account of dates and motive ("The origins and motivations of univalent foundations", *IAS Letter*, 2014): ias.edu sits behind a Cloudflare challenge, blocked for WebFetch and curl. Needed only if a page gives his motive (errors found in his own published work [U]) or the 2009 date.
- Lean 4 and homotopy type theory today (any library; the van Doorn 2021 Zulip remark) [U].
- Lean 3's release year: van Doorn and others say 2016, the mathlib paper "early 2017" [C, S8; S7]. A detail; avoid giving a year.
- Awodey's structuralism paper: journal venue (*Philosophia Mathematica*, 2014) [U]; preprint opened.
- Lurie: book years and publisher [U].

---

## 4. Placement options

Options, not decisions.

- **A. One paragraph in the higher-categories piece** (as the plan has it). Content in order: identity as a type (Martin-Löf); the homotopy reading (Hofmann–Streicher, then Awodey–Warren and Voevodsky, around 2006); univalence in the book's words with its caution (identity expanded, equivalence unchanged); what it gives (isomorphic structures identified, transport; the equivalence-of-categories example); what it rules out (a global choice operator, excluded middle for all types; the forms for propositions stay available); computation through cubical type theory and Cubical Agda; the contrast with Lean (equality proofs unique, Lean 2's HoTT mode not carried into Lean 3); Buzzard's finding that neither "=" captures "canonically isomorphic". Structuralism as Awodey's reading, attributed. The HoTT book as the source line.
- **B. Ripple on the category theory hub, line 32:** "central to homotopy type theory" is stronger than the book, which says homotopy theory has "relationships to higher category theory" and treats types as ∞-groupoids. Something like "closely tied to homotopy type theory" would match. Once the piece exists, the line can point to it.
- **C. Grothendieck page, one sentence (optional):** his use of "canonique" and "=" in EGA, as Buzzard reads it. It sits inside the person-page scope (a question about his own corpus), but it is a detail; only if the piece leans on Buzzard.
- **D. Persons.** A collaborative call; no case is made here for any new page now, since homotopy type theory is one paragraph "for now". Voevodsky is the one with a standing case (Fields Medal 2002 for motivic cohomology; founder of univalent foundations; 1966–2017 [C, via S14]); an external link for now, to be weighed if step 3 of the climb becomes active. Awodey, Warren, Coquand, Mörtberg, Buzzard, Lurie, Martin-Löf: external links.

## 5. Discard list

- The LEMₙ/ACₙ hierarchy beyond the one clause above; Diaconescu's theorem; singleton elimination and the hott3 tactics; Lean's `propext` and quotients.
- Canonicity proofs for cubical type theory, and the variants of cubical type theory.
- The Lean 3 release-year discrepancy.
- Buzzard's localisation example in detail, the pentagon axiom, the sign conventions in class field theory and homological algebra.
- Higher inductive types beyond a mention; the Bourbaki-style structure identity principle of Chapter 9.

---

## Sources

- **S1** The Univalent Foundations Program, *Homotopy Type Theory: Univalent Foundations of Mathematics* (Institute for Advanced Study, 2013), book version first-edition-82-g578b85c, https://hott.github.io/book/hott-online-82-g578b85c.pdf. Opened: Special Year page; Introduction pp. 1–12; Chapter 1 notes; §3.1 Example 3.1.9; §3.2; §3.4; bibliography.
- **S2** S. Awodey, M. A. Warren, "Homotopy theoretic models of identity types", arXiv:0709.0248 (2007); *Math. Proc. Cambridge Philos. Soc.* 146 (2009), 45–55. Abstract and record opened.
- **S3** Wikipedia, "Univalent foundations" (secondary).
- **S4** S. Awodey, "Structuralism, Invariance, and Univalence", preprint dated 4 March 2014, andrew.cmu.edu/user/awodey/preprints/siu.pdf. Abstract and §1 opened.
- **S5** *The Lean Language Reference*, §4.2 "Propositions" and §20.4.1 "Uniqueness of Equality Proofs", lean-lang.org/doc/reference/latest.
- **S6** *Theorem Proving in Lean 4*, ch. 12 "Axioms and Computation", lean-lang.org/theorem_proving_in_lean4.
- **S7** The mathlib Community, "The Lean Mathematical Library", CPP 2020, arXiv:1910.09336.
- **S8** F. van Doorn, J. von Raumer, U. Buchholtz, "Homotopy Type Theory in Lean", arXiv:1704.06781 (2017), §1.
- **S9** (a) README of github.com/leanprover/lean2 and its `hott/hott.md`; (b) README of github.com/gebner/hott3.
- **S10** C. Cohen, T. Coquand, S. Huber, A. Mörtberg, "Cubical Type Theory: a constructive interpretation of the univalence axiom", arXiv:1611.02108 (2016), TYPES 2015 post-proceedings. Abstract opened.
- **S11** A. Vezzosi, A. Mörtberg, A. Abel, "Cubical Agda: A Dependently Typed Programming Language with Univalence and Higher Inductive Types", *Proc. ACM Program. Lang.* 3, ICFP, art. 87 (2019), cse.chalmers.se/~abela/icfp19.pdf (abstract and introduction); Agda manual, "Cubical", agda.readthedocs.io.
- **S12** K. Buzzard, "Grothendieck's use of equality", arXiv:2405.10387v1 (16 May 2024). Full text opened.
- **S13** J. Lurie, *Higher Topos Theory*, arXiv:math/0608040. Abstract opened.
- **S14** Wikipedia, "Vladimir Voevodsky" (secondary).
- **S15** V. Voevodsky, "The origins and motivations of univalent foundations", *IAS Letter* 2014, ias.edu: **blocked** (Cloudflare).

---

## Cold check (2026-12-18)

A second researcher re-opened every source. No misquotation found; these corrections apply over the note above:

- **Locations.** "Somewhat misleading" is on p. 4 of the HoTT book (the sentence runs onto p. 5). The van Doorn and others passage is in §2, not §1. Buzzard puts the R[1/f] = R[1/g] argument in "section 1.3"; EGA I 1.3.3 is where the stronger M[1/f] = M[1/g] is claimed.
- **Buzzard, softened.** Fair headline: Buzzard, attributed, judges set-theoretic "=" too strong and HoTT's "=" too weak for Grothendieck's usage ("what I now believe is happening"); it is not a general finding of formalisation. Univalent formalisers report univalence making at least one textbook strategy formal (Zeuner and Mörtberg, arXiv 2212.02902, TYPES 2022, which Buzzard cites) [C]. Do not quote "no formal definition": his text reads "has no formal meeting" (sic).
- **Choice and Lean.** Lean's `Nonempty α` is a Prop, closer to the book's truncation ‖A‖; the matching result is Exercise 3.11 ("it is not the case that for all A : U we have ‖A‖ → A"), or p. 9 with Remark 3.2.5.
- **Ebner's Lean 3 port.** "No modifications to the Lean kernel are made"; the restricted system "is conjectured to be consistent"; a "work-in-progress port". So "rebuild" should not stand alone on a page; "a fenced-off fragment, conjectured consistent".
- **Propositions as types.** The book credits de Bruijn, Howard, Tait and Martin-Löf, never says "Curry–Howard"; Howard's manuscript is from 1969.
- **"Young field"** is the 2013 book's self-description; attribute it to the book, or source "minority" (open).
- **CT subject, line 32.** The book supports "intimately connected" (pp. 3, 4, 10, and p. 12: HoTT as the conjectured internal language of (∞,1)-toposes, "general consensus", "details remain to be worked out"). "Closely tied to" matches; "central to" goes a little further. Cite p. 12, not p. 1.
- **Open checks added.** Zeuner–Mörtberg full text against Buzzard §5; a post-2013 source for "minority"; Shulman 2019 on univalent universes in (∞,1)-toposes.
