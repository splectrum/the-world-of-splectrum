---
layout: default
lastmod: 2026-12-18
title: "The structure of vocabulary"
description: "The structure of vocabulary: concepts as wrappers around relations, the concept set and algorithm of a language game, and how that maps onto category theory."
---

[Home](/) > [Vocabulary](/vocabulary/) > [Concepts](/vocabulary/concepts/) > Structure

# The structure of vocabulary

A language game is a set of concepts and the ways they interact. [Concepts](/vocabulary/splectrum/#concept) are static wrappers around relations. The relations are of many kinds: definitional, derivational, cross-referential, idiomatic, narrowing, borrowing, and others. Exercised as rules, the relations are the game's [algorithm](/vocabulary/splectrum/#algorithm); the concepts taking part are its [concept set](/vocabulary/splectrum/#concept-set). The two are one structure seen from two sides: a concept is its relations wrapped, the algorithm is the same relations carried out.

**A vocabulary spans many language games.** Each game's concept set is a subset of a vocabulary, made explicit there. A game can be very small or large; a vocabulary is wider than any one of its games. A concept can take part in several games, with a different role in each. How games and vocabularies relate in detail is still open.

## A category-theoretic view

The decomposition maps onto category theory:

- **Concepts** → objects. The Yoneda lemma is the likeness for the wrapper: an object is known completely through its morphisms to all other objects.
- **Concept set** → the object set of a category, Ob(C), one per language game.
- **Vocabulary** → the objects that a family of such categories draws on. How to model the family is open.
- **Relations** → morphisms. Multiple kinds (definitional, derivational, idiomatic, cross-referential) coexist.
- **The algorithm** → morphisms composed, step by step: the relations in use.
- **A language game** → a category.
- **Cross-game mappings** (how one language game's terms map into another's) → functors between categories.

A functor carries both concepts and the relations among them. Translation in this frame isn't term-for-term substitution but preservation of how things hang together.
