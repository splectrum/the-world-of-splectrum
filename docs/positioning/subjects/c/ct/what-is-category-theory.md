---
layout: default
lastmod: 2026-12-25
title: "What Is Category Theory?"
description: "Category theory's origins and core ideas: categories, functors, natural transformations, the Yoneda lemma, higher categories, homotopy type theory."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Category Theory](/positioning/subjects/c/ct/) > What Is Category Theory?

# What Is Category Theory?

Category theory is the branch of mathematics that studies structure through relationships rather than through internal composition. Where set theory begins with elements and their membership, category theory begins with arrows — the ways objects relate to one another. The theory does not look inside an object: what it says about one, it says through the object's arrows, or *morphisms*.

## Origins

Category theory was developed in the 1940s by [Samuel Eilenberg](/positioning/persons/e/eilenberg/) and [Saunders Mac Lane](/positioning/persons/m/mac-lane/) in *algebraic topology*, the study of shapes by means of algebra. They wanted to say exactly when a construction is *natural*: made in the same way everywhere, with no arbitrary choice ([1942](#eilenberg-1942); [1945](#eilenberg-1945)). The notion of a natural transformation was their starting point; categories and functors followed as the supporting machinery, and the concept of a category was for the authors "essentially an auxiliary one" (quoted by [Marquis](#marquis-2019)).

What began as a working tool for algebraic topologists turned out to apply far more widely. With [Alexander Grothendieck](/positioning/persons/g/grothendieck/)'s abelian categories ([1957](#grothendieck-1957)), the spread of adjoint functors after Daniel Kan ([1958](#kan-1958)) and the work of [F. William Lawvere](/positioning/persons/l/lawvere/) in the 1960s, category theory became a framework in its own right — a language for studying mathematical structure across domains, and a proposed foundation for mathematics, which has not displaced set theory as the working one.

## Core ideas

**Categories.** A category consists of objects, arrows (morphisms) between them, a rule for composing arrows, and an identity arrow for each object. Composition is associative: if three arrows are joined, it does not matter which two are joined first. The arrows need not be maps: numbers form a category too, with an arrow from each number to every one that is not smaller. The objects have no internal structure visible to the apparatus; everything that can be said lives in the arrows.

**Functors.** A functor is a structure-preserving map between categories. It sends objects to objects and arrows to arrows, respecting composition and identity. The step from spaces to groups in algebraic topology is an example.

**Natural transformations.** A natural transformation leads from one functor to another: a family of arrows in the target category, one for each object of the source, compatible with every arrow of the source. It is the notion the theory was made for, and it is itself an arrow between arrows (see [higher categories](#higher-categories)).

**Adjoint functors.** Two functors running in opposite directions are *adjoint* if each is the best possible way back for the other. The concept is Daniel Kan's ([1958](#kan-1958)); what Lawvere made of it is told on [his page](/positioning/persons/l/lawvere/).

**The Yoneda lemma.** It says that an object is determined, up to isomorphism, by its relationships: by the arrows into it from every object of the category. Two objects whose patterns of arrows match throughout the category are isomorphic, matched by arrows in both directions that undo each other. The lemma holds in any category, and in enriched form too ([enriched category theory](/positioning/subjects/c/ct/enriched-category-theory/)).

## Higher categories

Once natural transformations are admitted as arrows between functors, the same construction can be iterated. A 2-category has objects, arrows between them, and arrows between those arrows. The pattern continues: n-categories and, in the limit, ∞-categories. Each level allows finer articulation of how things relate — relations between relations, comparisons between comparisons, indefinitely up. Higher category theory is now a field of its own, closely tied to homotopy type theory.

**Homotopy type theory.** In Martin-Löf's type theory (1970s), "a equals b" is itself a type, whose elements are the ways of identifying a with b. Around 2006 Steve Awodey and Michael Warren, and independently [Vladimir Voevodsky](https://en.wikipedia.org/wiki/Vladimir_Voevodsky), read this geometrically: a type is a space and an identification a path, so that two things can be equal in more than one way. Voevodsky's univalence axiom is, as the [*Homotopy Type Theory*](#univalent-2013) book (2013) states it, "identity is equivalent to equivalence": the notion of identity is widened until it coincides with that of equivalence. The proof assistant Lean takes equality the other way: its [language reference](#lean-reference) states that "two mathematical objects cannot be equal in different ways". [Kevin Buzzard](#buzzard-2024) (2024), reading Grothendieck's use of "equal" for "canonically isomorphic", judges set-theoretic equality too strong and univalent identity "too weak (things can be equal in more than one way, in contrast to Grothendieck's usage of the term)".

## References

- <span id="buzzard-2024"></span>**[Buzzard, Kevin](https://en.wikipedia.org/wiki/Kevin_Buzzard)** (2024). [Grothendieck's use of equality](https://arxiv.org/abs/2405.10387). Preprint, arXiv:2405.10387.
- <span id="eilenberg-1942"></span>**[Eilenberg, Samuel](/positioning/persons/e/eilenberg/)** and [Saunders Mac Lane](/positioning/persons/m/mac-lane/) (1942). [Natural isomorphisms in group theory](https://doi.org/10.1073/pnas.28.12.537). *Proceedings of the National Academy of Sciences* 28(12): 537–543.
- <span id="eilenberg-1945"></span>**[Eilenberg, Samuel](/positioning/persons/e/eilenberg/)** and [Saunders Mac Lane](/positioning/persons/m/mac-lane/) (1945). [General theory of natural equivalences](https://doi.org/10.1090/S0002-9947-1945-0013131-6). *Transactions of the American Mathematical Society* 58: 231–294.
- <span id="grothendieck-1957"></span>**[Grothendieck, Alexander](/positioning/persons/g/grothendieck/)** (1957). [Sur quelques points d'algèbre homologique](https://doi.org/10.2748/tmj/1178244839). *Tôhoku Mathematical Journal* 9(2): 119–221.
- <span id="kan-1958"></span>**[Kan, Daniel M.](https://en.wikipedia.org/wiki/Daniel_Kan)** (1958). [Adjoint functors](https://doi.org/10.1090/S0002-9947-1958-0131451-0). *Transactions of the American Mathematical Society* 87(2): 294–329.
- <span id="lean-reference"></span>**Lean FRO** (n.d.). [Propositional equality: uniqueness of equality proofs](https://lean-lang.org/doc/reference/latest/Basic-Propositions/Propositional-Equality/), §20.4.1. *The Lean Language Reference*.
- <span id="marquis-2019"></span>**Marquis, Jean-Pierre** (2019). [Category theory](https://plato.stanford.edu/entries/category-theory/). *Stanford Encyclopedia of Philosophy* (first published 6 December 1996; substantive revision 29 August 2019).
- <span id="univalent-2013"></span>**The Univalent Foundations Program** (2013). [*Homotopy Type Theory: Univalent Foundations of Mathematics*](https://homotopytypetheory.org/book/). Institute for Advanced Study.
