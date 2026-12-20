---
layout: default
lastmod: 2026-12-20
title: "What is a language? SPLectrum's take"
description: "SPLectrum's take on language: a line of symbols with layers of meaning on top, grammar, language games, games in relation, and category theory."
---

[Home](/) > [Language](/language/) > [What is a language?](/language/what-is-a-language/) > SPLectrum's take

# SPLectrum's take

Language can be taken as a line of symbols with layers of meaning modulated on top of it. The layers are still being uncovered; the outline here follows them from the bottom up.

## The signal

The carrier, the [medium](/vocabulary/splectrum/#medium), is a line: a line in time, as speech is, or a line of written symbols, as a text is. Whatever is expressed is turned into a sequence, one after the other, and the order counts. Taking it in starts from that line. At its most general, as in [Shannon's](/positioning/persons/s/shannon/) theory of communication, the line is a stream of symbols, each selected from a set of possible ones, and how much it carries can be measured apart from what it means.

## Symbols

The line comes in units: sounds and words in speech, letters and words in writing. A stream of speech has no divisions of its own; the units are what a language makes of it. A symbol is such a unit, recognised again wherever it turns up.

## Grammar: the first layer of meaning

Grammar is how the symbols combine, and it already carries meaning, because what it encodes are relations: who does what to whom, what belongs with what, what depends on what. "The dog bites the man" and "the man bites the dog" use the same symbols; the order makes the difference. Structure is built from the line here: the line is the [information](/vocabulary/splectrum/#information), what comes in.

Grammar is itself a language game, the first one, and a local one: its relations live mostly within the sentence. It lies so close to the line that the carrier is often spoken of as natural language with its grammar.

## Concepts and language games on top

With grammar in place, concepts come in. A [concept](/vocabulary/splectrum/#concept) identifies a set of relations. It is a label, not a building block: it is what it is by its place among the others.

A [language game](/vocabulary/splectrum/#language-game) is a game of rules and interaction: a dynamic, algorithmic play in which relations are expressed. The concepts taking part form its [concept set](/vocabulary/splectrum/#concept-set), and the play is its [algorithm](/vocabulary/splectrum/#algorithm) running. Within a game a concept tends to have a narrower meaning than the same word has in general: the game uses it only as far as its play needs. The term *language game* is Wittgenstein's; the sense here is SPLectrum's.

These games are modulated on top of grammar. Their concepts' relations are expressed through it, but their [continuation](/vocabulary/splectrum/#continuation) runs well beyond the sentence. A natural language is like a carrier of whole sets of language games. Seen at rest, a [vocabulary](/vocabulary/concepts/what-is-a-vocabulary/) is the concepts made explicit, wider than any one game: each game draws on a subset of it, in its own narrower sense.

## Larger structure

Sentences gather into paragraphs, paragraphs into chapters, chapters into a book, each with an organisation of its own. The sequence is kept throughout; what changes is the step size: letter, word, sentence, paragraph, chapter. Each step size has its own what-comes-next.

## Games in relation

Beyond any one game lie the relations between games: the same word playing a narrow role in one game and another elsewhere, a move in one game carried into another, two games sharing a structure. The many games in relation count as much towards understanding as the grammar does.

What a model absorbs in training is all of this together, the layers and the many games; the skill generative AI displays emerges from that whole. Whether that amounts to understanding is disputed.

## Where category theory comes in, and why

[Category theory](/positioning/subjects/c/ct/) is a mathematics of objects and the arrows between them, and in it an object is fully characterised by its arrows: the [Yoneda lemma](/positioning/subjects/c/ct/what-is-category-theory/#core-ideas). A concept, a label for a set of relations, is like that.

In a language game, relations are expressed in motion, and that is where category theory comes in. Expressing the static relations is not the challenge: a concept set at rest can be drawn as a category, its concepts as objects and their relations as arrows. The challenge is the dynamic process of meaning expression, the concepts in motion: to express it, and through that to gain understanding of it.

The work so far gives footholds:

- **The line and what goes with what.** Texts as objects, with an arrow from a text to each text that continues it, carrying how likely that continuation is. A text is then known by its profile of what can follow: its meaning read as [continuation](/vocabulary/splectrum/#continuation). Arrows with values on them are the subject of [enriched category theory](/positioning/subjects/c/ct/enriched-category-theory/); the construction is [the enriched category of texts](/positioning/subjects/c/ct/category-theory-of-language/#the-enriched-category-of-texts).
- **Grammar.** Grammar read as types that combine, and meaning composed along the grammar; going from sentences to texts, the meaning of a word changes as the text goes on: [grammar as a calculus of types](/positioning/subjects/c/ct/category-theory-of-language/#grammar-as-a-calculus-of-types) and [composing meaning along a grammar](/positioning/subjects/c/ct/category-theory-of-language/#composing-meaning-along-a-grammar).
- **Concepts.** From a table of units (characters, words) against the contexts they occur in, a round trip between the two sides has fixed points. With yes-or-no entries these are classes of units together with what they share, each determining the other: the formal concepts of formal concept analysis; on real text, from context counts alone, they give classes such as vowels and consonants, or {could, did, do}. A class known by what it shares is like a concept in the sense above: [formal concepts from the nucleus](/positioning/subjects/c/ct/category-theory-of-language/#formal-concepts-from-the-nucleus).
- **Openness.** Each text's spread over what can follow has an entropy, a measure of how open its continuation is; the size (magnitude) of a space of texts built from those probabilities comes out as a sum of entropies of this kind, plus the number of possible outputs: [magnitude and diversity](/positioning/subjects/c/ct/probability-and-entropy/#magnitude-and-diversity).

Once games or languages are set up as categories, a mapping between them that keeps the relations can be read as a [functor](/positioning/subjects/c/ct/what-is-category-theory/#core-ideas): games in relation. Comparing such mappings is a level higher.

Part of the fit comes free with the tool: the Yoneda lemma holds in any category, so a relational reading is available for anything set up as one. What is not free is what real text gives when set up this way: profiles of continuation, and context counts whose fixed points are recognisable classes.

The category of texts knows one kind of step, a text and what extends it, and takes the probabilities as given; the grammar and concept footholds stay with the sentence, the word or the character. The open part, the challenge above, is continuation across the scales, from sentence to book, and between games, while the games are being played.

## How far it reaches

[Being implies language](/seed/original/). Wherever something stands apart from its context and relates to it, there is language: animal signalling, a cell finding its way to food, the genetic code, as much as human speech. The signals differ widely, and so do the units, the relations and the games built on them. Taken that generally, as a stream of symbols on a carrier with meaning on top, the outline is not tied to words, and may reach down to the cell, where meaning can be read as what makes a difference to staying viable ([semantic information](/positioning/seed/semantic-information/)).
