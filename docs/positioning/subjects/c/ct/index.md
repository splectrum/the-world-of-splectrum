---
layout: default
lastmod: 2026-12-22
title: "Category Theory"
description: "The branch of mathematics that studies structure through relationships: what it is, enriched and higher categories, probability, language, where it lives."
index_name: "Category theory"
field: "mathematics"
summary: "Category theory is the branch of mathematics that studies structure through relationships rather than through internal composition: objects are known by their arrows, and the Yoneda lemma says an object is completely characterised by its relationships to all the others. It is used across mathematics, logic, computer science and theoretical physics, and increasingly in linguistics and philosophy."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Category Theory

# Category Theory

{% include subject-summary.html %}

Where set theory begins with elements and their membership, category theory begins with arrows: the ways objects relate to one another.

## What is category theory?

- **[What is category theory?](/positioning/subjects/c/ct/what-is-category-theory/)** — its origins with Eilenberg and Mac Lane in the 1940s, and the core ideas: categories, functors, natural transformations and the Yoneda lemma.

## Enriched category theory

- **[Enriched category theory](/positioning/subjects/c/ct/enriched-category-theory/)** — categories whose arrows carry values from a chosen base: truth values (orderings), distances (Lawvere's metric spaces, 1973), probabilities. Its origins in the 1960s and Kelly's book (1982), the enriched Yoneda lemma, and Isbell conjugation with its fixed points, the nucleus.

## Probability and entropy

- **[Probability and entropy](/positioning/subjects/c/ct/probability-and-entropy/)** — random processes as arrows (Lawvere, Giry), Markov categories for statistics (Fritz), Shannon entropy as the only well-behaved measure of information loss (Baez, Fritz and Leinster), and magnitude, a size of categories that meets diversity and entropy (Leinster).

## Higher categories

- **[Higher categories](/positioning/subjects/c/ct/what-is-category-theory/#higher-categories)** — arrows between arrows, iterated: 2-categories, n-categories, ∞-categories; and homotopy type theory, where identity itself has structure and Voevodsky's univalence axiom widens identity to coincide with equivalence.

## Category theory of language

- **[Category theory of language](/positioning/subjects/c/ct/category-theory-of-language/)** — three lines: grammar as a calculus of types (Lambek), meaning composed along a grammar (DisCoCat), and structure from text statistics alone (Bradley, Terilla, Vlassopoulos, Gastaldi): the enriched category of texts, formal concepts from the nucleus, and the structuralist claim with the view it argues against.

## Where it lives now

Category theory is now a common tool across mathematics and theoretical computer science, and is applied well beyond them.

**Mathematics.** Algebraic topology, homological algebra and algebraic geometry are written in its language. Toposes, introduced by [Grothendieck](/positioning/persons/g/grothendieck/) in algebraic geometry and axiomatised by [Lawvere](/positioning/persons/l/lawvere/) and Myles Tierney around 1970, behave both like universes of sets and like generalised spaces; with Lawvere's axioms for the category of sets (1964) they give category-theoretic foundations for mathematics, an alternative that has not displaced set theory as the working foundation. For arrows between arrows and homotopy type theory, see [higher categories](/positioning/subjects/c/ct/what-is-category-theory/#higher-categories).

**Logic and computer science.** Logical operations become categorical constructions, the quantifiers as adjoint functors (Lawvere). Joachim Lambek showed that typed lambda calculus and intuitionistic proofs share the equational theory of cartesian closed categories, a link sometimes called the Curry–Howard–Lambek correspondence. Eugenio Moggi used monads to structure the semantics of programming languages (1989, 1991), Philip Wadler carried them into functional programs, and Haskell has used them for input and output since 1996; its library calls the monad "a concept from a branch of mathematics known as category theory", adding that a programmer had best "think of a monad as an abstract datatype of actions".

**Probability and statistics.** Random processes as arrows, Markov categories, and entropy characterised from the arrows: see [probability and entropy](/positioning/subjects/c/ct/probability-and-entropy/).

**Physics.** Michael Atiyah axiomatised topological quantum field theories in 1988 on the model of homology theories, which he describes as functors; John Baez and James Dolan proposed (1995) to describe extended theories as higher functors out of a free higher category, the cobordism hypothesis, which would classify them. Samson Abramsky and Bob Coecke recast quantum mechanics in 2004 in terms of "compact closed categories with biproducts", which led to the ZX-calculus for qubits (Coecke and Ross Duncan) and the diagrammatic textbook *Picturing Quantum Processes* (Coecke and Aleks Kissinger, 2017).

**Machine learning.** Backpropagation has been described as a functor (Brendan Fong, David Spivak and Tuyéras, 2019) and gradient-based learning in terms of lenses and parametrised maps (2021); a 2024 position paper proposes monads valued in a 2-category of parametric maps as one theory of network architectures. In interpretability, one proposal draws models as string diagrams ("compositional interpretability", Tull, Coecke and others, 2024).

**Language.** Grammar as a calculus of types, meaning composed along a grammar, and structure from text statistics: see [category theory of language](/positioning/subjects/c/ct/category-theory-of-language/).

**Applied category theory.** The field describes itself as efforts "to transport the ideas of category theory from mathematics to other disciplines in science, engineering, and industry". It has an annual conference (since Leiden, 2018), the journal *Compositionality* (from 2019), the Topos Institute (founded by Fong and Spivak in Berkeley, 2019), and Fong and Spivak's textbook *An Invitation to Applied Category Theory: Seven Sketches in Compositionality* (2019), which pairs databases, co-design and electric circuits with categorical structures such as [enrichment](/positioning/subjects/c/ct/enriched-category-theory/) and toposes. Its models include epidemiological stock-and-flow models and biochemical reaction networks.

**Philosophy.** The *Stanford Encyclopedia of Philosophy* entry, by Jean-Pierre Marquis, opens on what category theory is: "At minimum, it is a powerful language, or conceptual framework". For about fifteen years after Eilenberg and Mac Lane's 1945 paper, it recounts, the theory was "a convenient language"; it "became more than a convenient language" with Grothendieck's abelian categories (1957) and the spread of adjoint functors after Kan (1958). The entry asks whether category theory is an alternative to set theory as a foundation, "or whether it is foundational in a different sense altogether"; it judges the autonomy of categorical foundations no longer questioned and their philosophical justification the open issue. Whether category theory gives a framework for mathematical structuralism is disputed between Geoffrey Hellman (2003), who objected that purely structural objects cannot be located, and Steve Awodey and Colin McLarty, who replied in 2004.
