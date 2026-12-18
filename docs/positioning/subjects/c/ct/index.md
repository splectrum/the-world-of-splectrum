---
layout: default
lastmod: 2026-12-18
title: "Category Theory"
description: "The branch of mathematics that studies structure through relationships: what it is, enriched and higher categories, language, and where it lives now."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Category Theory

# Category Theory

Category theory is the branch of mathematics that studies structure through relationships rather than through internal composition. Where set theory begins with elements and their membership, category theory begins with arrows — the ways objects relate to one another. One of its deepest results, the Yoneda lemma, says that an object is completely characterised by its relationships to all the others.

It is now used across mathematics, logic, computer science, theoretical physics, and increasingly in linguistics and philosophy.

## What is category theory?

- **[What is category theory?](/positioning/subjects/c/ct/what-is-category-theory/)** — its origins with Eilenberg and Mac Lane in the 1940s, and the core ideas: categories, functors, natural transformations and the Yoneda lemma.

## Enriched category theory

In an ordinary category, between two objects there is a set of arrows. In an enriched category that set is replaced by an object of some other kind: an abelian group, a vector space, or simply a value — yes or no (orderings), a distance, a probability. Enriched categories were developed in the mid-1960s; Kelly traces their advocacy in print to [Saunders Mac Lane](/positioning/persons/m/mac-lane/)'s Boulder lectures of 1963, followed by Linton, Kelly, Bénabou, and Eilenberg and Kelly. [F. William Lawvere](/positioning/persons/l/lawvere/) showed in 1973 that a metric space can be regarded as such a category, so that "by specializing the constructions and theorems of general category theory we can deduce a large part of general metric space theory" ("Metric spaces, generalized logic, and closed categories"). [Max Kelly](https://en.wikipedia.org/wiki/Max_Kelly)'s *Basic Concepts of Enriched Category Theory* (1982) answered the lack of any "connected account of the theory". The Yoneda lemma holds in an enriched form. Isbell conjugation, which Lawvere called "an extremely fundamental construction in enriched category theory" ("Taking categories seriously", 1986), turns a profile by arrows in into a profile by arrows out, and back.

## Higher categories

Once natural transformations are admitted as arrows between functors, the same construction can be iterated. A 2-category has objects, arrows between them, and arrows between those arrows. The pattern continues: n-categories and, in the limit, ∞-categories. Each level allows finer articulation of how things relate — relations between relations, comparisons between comparisons, indefinitely up. Higher category theory is now a substantial subfield in its own right, closely tied to homotopy type theory and to recent foundational programmes.

## Category theory of language

[Joachim Lambek](https://en.wikipedia.org/wiki/Joachim_Lambek)'s 1958 calculus of syntactic types (categorial grammar, where "category" means grammatical type) received a category-theoretic reading from Lambek himself in 1968; his pregroup grammars followed in 1999. The [DisCoCat](https://en.wikipedia.org/wiki/DisCoCat) programme (Coecke, Sadrzadeh and Clark, 2010) composes distributional word meanings along those grammars. A third line starts from text statistics. Tai-Danae Bradley, John Terilla and Yiannis Vlassopoulos treat texts as a category whose arrows carry the probability that one text extends another: an [enriched category](/positioning/subjects/c/ct/#enriched-category-theory) that, in their words, "describes what goes with what" ([2021](https://arxiv.org/abs/2106.07890)). In 2024 Bradley, Juan Luis Gastaldi and Terilla took a table of words against their contexts: the round trip between the two sides (Isbell conjugation) has fixed points, the nucleus, which for a yes-or-no table are the formal concepts of formal concept analysis; graded values are the programme they set out. They argued that this mathematics supports "a return to a structuralist approach to language", against the view, which they cite from Emily Bender and Alexander Koller, that meaning is the relation between a linguistic form and communicative intent ([*Notices of the AMS*](https://doi.org/10.1090/noti2868)).

## Where it lives now

Category theory has settled into a working role across several disciplines.

In mathematics, it provides shared vocabulary across algebra, topology, geometry, and logic. Topos theory — categories that behave like the category of sets — gives an alternative foundation for set-theoretic and logical work.

In computer science, it underwrites the semantics of typed functional programming languages (Haskell's type system is overtly categorical), and it is the natural setting for denotational semantics and program logics.

In theoretical physics, monoidal and higher categories appear in topological quantum field theory and in categorical formulations of quantum mechanics.

In linguistics, see [category theory of language](/positioning/subjects/c/ct/#category-theory-of-language).

In philosophy, debates around category theory continue — particularly the question of whether categorical foundations replace, complement, or merely re-express set-theoretic ones, and what to make of structuralism in the light of categorical practice.
