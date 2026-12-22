---
layout: default
lastmod: 2026-12-22
title: "What Is Category Theory?"
description: "Category theory's origins and core ideas: categories, functors, natural transformations, the Yoneda lemma, higher categories, homotopy type theory."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Category Theory](/positioning/subjects/c/ct/) > What Is Category Theory?

# What Is Category Theory?

Category theory is the branch of mathematics that studies structure through relationships rather than through internal composition. Where set theory begins with elements and their membership, category theory begins with arrows — the ways objects relate to one another. An object has no interior; it is characterised entirely by its morphisms.

## Origins

Category theory was developed in the 1940s by [Samuel Eilenberg](/positioning/persons/e/eilenberg/) and [Saunders Mac Lane](/positioning/persons/m/mac-lane/) as a way of tracking structural relationships in algebraic topology. They needed precise language for what it meant to say that one mathematical construction behaves the same way as another in a different setting. The notion of a natural transformation was their starting point; categories and functors followed as the supporting machinery.

What began as a working tool for algebraic topologists turned out to apply far more widely. By the 1960s, with the work of [F. William Lawvere](/positioning/persons/l/lawvere/) and [Alexander Grothendieck](/positioning/persons/g/grothendieck/), category theory had become a framework in its own right — a language for studying mathematical structure across domains, and eventually a candidate foundation for mathematics itself.

## Core ideas

**Categories.** A category consists of objects, arrows (morphisms) between them, a rule for composing arrows, and an identity arrow for each object. The objects have no internal structure visible to the apparatus; everything that can be said lives in the arrows.

**Functors.** A functor is a structure-preserving map between categories. It sends objects to objects and arrows to arrows, respecting composition and identity. A functor cannot invent a morphism in the target category that has no basis in the source — its work is to carry structure across, not to create it.

**Natural transformations.** A way of comparing functors. A natural transformation is a systematic family of arrows relating one functor to another, coherent in the way they sit across the source category. With objects, functors, and natural transformations in place, category theory begins to look at itself: arrows between arrows, the mathematics of mathematics.

**The Yoneda Lemma.** One of category theory's deepest and most-used results. It states that the totality of an object's relationships — the way every other object in the category maps into it — is a complete characterisation of that object. Two objects whose pattern of relationships matches throughout the category are isomorphic. There is no hidden essence behind the arrows; the relational profile is the object. Yoneda is what makes category theory's relational stance not just a slogan but a theorem.

## Higher categories

Once natural transformations are admitted as arrows between functors, the same construction can be iterated. A 2-category has objects, arrows between them, and arrows between those arrows. The pattern continues: n-categories and, in the limit, ∞-categories. Each level allows finer articulation of how things relate — relations between relations, comparisons between comparisons, indefinitely up. Higher category theory is now a substantial subfield in its own right, closely tied to homotopy type theory and to recent foundational programmes.

**Homotopy type theory.** In Martin-Löf's type theory (1970s), "a equals b" is itself a type, whose elements are the ways of identifying a with b. Around 2006, in independent work inspired by Hofmann and Streicher's earlier groupoid interpretation, Steve Awodey and Michael Warren, and [Vladimir Voevodsky](https://en.wikipedia.org/wiki/Vladimir_Voevodsky), read this geometrically: a type is a space, an identification a path, an identification of identifications a path between paths, so that types behave as ∞-groupoids. Voevodsky's univalence axiom is, as the [*Homotopy Type Theory*](#univalent-2013) book (2013) states it, "(A = B) ≃ (A ≃ B)": "identity is equivalent to equivalence". The [book](#univalent-2013) calls the reading "equivalent types are identical" "somewhat misleading": univalence expands the notion of identity until it coincides with the unchanged notion of equivalence. With it, properties and constructions are transported along any equivalence; a result such as "every fully faithful and essentially surjective functor is an equivalence of categories", which in set theory is equivalent to the axiom of choice, becomes "just true". Univalence rules out a global choice operator and excluded middle for all types, while excluded middle for propositions and the axiom of choice for sets remain consistent with it. Cubical type theory makes univalence a theorem with computational content. The proof assistant Lean takes equality the other way: its [language reference](#lean-reference) states that "two mathematical objects cannot be equal in different ways". [Kevin Buzzard](#buzzard-2024), reading Grothendieck's use of "equal" for "canonically isomorphic", judges set-theoretic equality too strong and univalent identity "too weak (things can be equal in more than one way, in contrast to Grothendieck's usage of the term)". Awodey states a "Principle of Structuralism: Isomorphic objects are identical", and holds that univalence gives the foundation "a distinctly structural character". In 2013 the [book](#univalent-2013) expected homotopy type theory to be the internal language of higher toposes, noting that "details remain to be worked out".

## References

- <span id="buzzard-2024"></span>**[Buzzard, Kevin](https://en.wikipedia.org/wiki/Kevin_Buzzard)** (2024). [Grothendieck's use of equality](https://arxiv.org/abs/2405.10387). Preprint, arXiv:2405.10387.
- <span id="lean-reference"></span>**Lean FRO** (n.d.). [Propositional equality: uniqueness of equality proofs](https://lean-lang.org/doc/reference/latest/Basic-Propositions/Propositional-Equality/), §20.4.1. *The Lean Language Reference*.
- <span id="univalent-2013"></span>**The Univalent Foundations Program** (2013). [*Homotopy Type Theory: Univalent Foundations of Mathematics*](https://homotopytypetheory.org/book/). Institute for Advanced Study.
