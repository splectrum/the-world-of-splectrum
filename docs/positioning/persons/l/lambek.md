---
layout: default
lastmod: 2026-12-30
title: "Joachim Lambek (1922–2014)"
description: "Joachim Lambek: grammar as a calculation with types, pregroup grammars, categories as systems of proof, and the lambda calculus."
summary: "Joachim Lambek was a German-born Canadian mathematician who made grammar a calculation that tests whether a string of words is a sentence."
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Lambek

# Joachim Lambek (1922–2014)

{% include person-summary.html %}

[Lambek](https://www.math.mcgill.ca/triples/lambek97/Lambek.biography.html) was born in Leipzig in 1922 and had to leave his school in 1938 under a Nazi decree. He escaped to England, was interned and sent to Canada, and learnt mathematics in the camp. He took his doctorate at McGill University in 1950 and taught there until 1992. A year in Zurich, where [Lawvere](/positioning/persons/l/lawvere/) was working, turned him towards category theory. He died in 2014 ([McGill resolution](#mcgill-2014)).

---

## Grammar

**The Lambek calculus**, which he called the *syntactic calculus*, is a way to find by calculation whether words form a sentence. There are two basic types, *n* for a name and *s* for a sentence, and others are built from them. *Works* has the type *n*\\*s*: with a name on its left it gives a sentence. So *John works* is *n* followed by *n*\\*s*, which gives *s* ([1958](#lambek-1958)). This is a logic in which order counts and nothing may be dropped or used twice ([Michael Moortgat](#moortgat-2010)).

**Categorial grammar** gives each word a type and builds sentences from the types. It was begun by [Kazimierz Ajdukiewicz](#ajdukiewicz-1935), carried on by [Yehoshua Bar-Hillel](#bar-hillel-1953), and Lambek built on both. "Category" here means a type of word, not the categories of mathematics. He warned that his system does not fit every sentence, and took comfort in the words of [Sapir](/positioning/persons/s/sapir/): "All grammars leak" ([1958](#lambek-1958)). His calculus had an effect on computational linguistics only from the 1980s ([Moortgat](#moortgat-2010)). More is told under [category theory of language](/positioning/subjects/c/ct/category-theory-of-language/).

**Pregroup grammar.** In this simpler version of the calculus each type has a left and a right partner, its *adjoints*. Neighbours that fit cancel out, and the words are a sentence if *s* is left ([1999](#lambek-1999); [*From Word to Sentence*](#lambek-2008), 2008). Looking back, Lambek found the approach already implicit in the work of the linguist [Zellig Harris](/positioning/persons/h/harris/) ([2008](#lambek-2008)).

---

## Logic and categories

**Categories as deductive systems.** A *category* is a system of objects and arrows between them. In 1968 he proposed to read it as a system of proofs, the objects being statements and the arrows proofs leading from one to another, and he read his calculus of 1958 in the same way ([1968](#lambek-1968); [Jean-Pierre Marquis](#marquis-2019)).

**The Curry–Howard–Lambek correspondence** says that proofs, programs and the arrows of a certain kind of category match one another. Curry and Howard had linked proofs with programs, and Lambek added categories. The *lambda calculus* is a way to write functions as formulas. If one adds types to it, he showed, it amounts to the same thing as a *cartesian closed category*, one in which the arrows between two objects can themselves be gathered into an object ([1980](#lambek-1980); [with P. J. Scott](#lambek-1986), 1986; [Thierry Coquand](#coquand-2026)). The cartesian closed category he credits to Lawvere ([2008](#lambek-2008)).

**The free topos.** A *topos* is a category in which one can do mathematics much as one does it with sets. The *free* topos is the one that contains only what the rules themselves produce. Lambek proposed it as a foundation of mathematics on which people of different philosophies might agree ([Marquis](#marquis-2019)).

---

## Computing

**The infinite abacus** is a very simple computing machine that Lambek described in [1961](#lambek-1961b): places without end, and counters that are put down or taken away one at a time. It can compute whatever any computer can.

---

## Criticism

**The reach of type grammars.** Types of this kind describe only a small share of sentences, and the rest must be got from them by transformations, [Chomsky](/positioning/persons/c/chomsky/) held, as Lambek reports him ([1958](#lambek-1958)).

**Context-free grammars** describe sentences as phrases set within phrases, and cannot follow links that cross one another. Both of Lambek's grammars are of this kind ([Mati Pentus](#pentus-1993); [Wojciech Buszkowski](#buszkowski-2001)). In Swiss German and in Dutch, verbs and the nouns that belong to them can cross in this way, and so pregroup grammar alone does not reach them, as Lambek himself points out ([2008](#lambek-2008)). More is told under [natural and formal languages](/positioning/subjects/l/language/formal-languages/natural-and-formal-languages/).

---

## References

- <span id="ajdukiewicz-1935"></span>**[Ajdukiewicz, Kazimierz](https://en.wikipedia.org/wiki/Kazimierz_Ajdukiewicz)** (1935). Die syntaktische Konnexität. *Studia Philosophica* 1: 1–27.
- <span id="bar-hillel-1953"></span>**[Bar-Hillel, Yehoshua](https://en.wikipedia.org/wiki/Yehoshua_Bar-Hillel)** (1953). [A quasi-arithmetical notation for syntactic description](https://doi.org/10.2307/410452). *Language* 29(1): 47–58.
- <span id="buszkowski-2001"></span>**Buszkowski, Wojciech** (2001). [Lambek grammars based on pregroups](https://doi.org/10.1007/3-540-48199-0_6). In *Logical Aspects of Computational Linguistics* (Lecture Notes in Computer Science 2099), 95–109. Berlin: Springer.
- <span id="coquand-2026"></span>**[Coquand, Thierry](https://en.wikipedia.org/wiki/Thierry_Coquand)** (2026). [Type theory](https://plato.stanford.edu/entries/type-theory/). *Stanford Encyclopedia of Philosophy* (first published 8 February 2006; substantive revision 20 November 2026).
- <span id="lambek-1958"></span>**Lambek, Joachim** (1958). [The mathematics of sentence structure](https://doi.org/10.1080/00029890.1958.11989160). *The American Mathematical Monthly* 65(3): 154–170. Scan of the issue: [Internet Archive](https://archive.org/details/sim_american-mathematical-monthly_1958-03_65_3).
- <span id="lambek-1961b"></span>**Lambek, Joachim** (1961). [How to program an infinite abacus](https://doi.org/10.4153/CMB-1961-032-6). *Canadian Mathematical Bulletin* 4(3): 295–302.
- <span id="lambek-1968"></span>**Lambek, Joachim** (1968). [Deductive systems and categories I](https://doi.org/10.1007/BF01703261). *Mathematical Systems Theory* 2(4): 287–318.
- <span id="lambek-1980"></span>**Lambek, Joachim** (1980). From λ-calculus to cartesian closed categories. In J. Seldin and J. Hindley (eds), *To H. B. Curry: Essays on Combinatory Logic, λ-calculus and Formalism*, 375–402. London: Academic Press.
- <span id="lambek-1986"></span>**Lambek, Joachim** and P. J. Scott (1986). [*Introduction to Higher Order Categorical Logic*](https://archive.org/details/introductiontohi0000lamb) (Cambridge Studies in Advanced Mathematics 7). Cambridge: Cambridge University Press.
- <span id="lambek-1999"></span>**Lambek, Joachim** (1999). [Type grammar revisited](https://doi.org/10.1007/3-540-48975-4_1). In *Logical Aspects of Computational Linguistics* (Lecture Notes in Computer Science 1582), 1–27. Berlin: Springer.
- <span id="lambek-2008"></span>**Lambek, Joachim** (2008). *From Word to Sentence: A Computational Algebraic Approach to Grammar*. Polimetrica. Author's manuscript: [McGill](https://www.math.mcgill.ca/barr/lambek/pdffiles/2008lambek.pdf).
- <span id="marquis-2019"></span>**Marquis, Jean-Pierre** (2019). [Category theory](https://plato.stanford.edu/entries/category-theory/). *Stanford Encyclopedia of Philosophy* (first published 6 December 1996; substantive revision 29 August 2019).
- <span id="mcgill-2014"></span>**McGill University, Faculty of Science** (2014). [Resolution on the death of Emeritus Professor Joachim (Jim) Lambek](https://www.mcgill.ca/science/files/science/facultyagendadocuments-december_2_2014-_one_file_combined_0.pdf), read by [Henri Darmon](https://en.wikipedia.org/wiki/Henri_Darmon). Minutes of the meeting of 21 October 2014, in the agenda documents for 2 December 2014.
- <span id="moortgat-2010"></span>**Moortgat, Michael** (2010). [Typelogical grammar](https://plato.stanford.edu/entries/typelogical-grammar/). *Stanford Encyclopedia of Philosophy* (first published 7 September 2010).
- <span id="pentus-1993"></span>**Pentus, Mati** (1993). [Lambek grammars are context free](https://doi.org/10.1109/LICS.1993.287565). In *Proceedings of the Eighth Annual IEEE Symposium on Logic in Computer Science*, 429–433.
