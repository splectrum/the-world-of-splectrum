---
layout: default
lastmod: 2026-12-18
title: "Enriched Category Theory"
description: "Categories whose arrows carry values (truth values, distances, probabilities): Lawvere's metric spaces, the enriched Yoneda lemma, Isbell conjugation."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Category Theory](/positioning/subjects/c/ct/) > Enriched Category Theory

# Enriched Category Theory

In an ordinary category, between any two objects there is a set of arrows. In an enriched category that set is replaced by an object taken from a chosen base, in the simplest cases a single value. The base supplies its own way of combining its objects, and the composition law is stated with it. Most of category theory carries over: in [Max Kelly](#kelly-1982)'s words, "Most of the results apply equally to categories and to V-categories, without a word's being changed in the statement or the proof".

## Origins

Enriched categories were developed in the mid-1960s: [Saunders Mac Lane](#mac-lane-1965)'s paper of 1965, from his Boulder lectures of 1963; the independent accounts of Bénabou and of Maranda (1965); and [Samuel Eilenberg](#eilenberg-1966) and [Kelly](#eilenberg-1966)'s ["Closed Categories"](#eilenberg-1966) (La Jolla, 1965, published 1966). [Kelly](#kelly-1982)'s [*Basic Concepts of Enriched Category Theory*](#kelly-1982) (1982) answered the lack of any "connected account of the theory".

## Values on the arrows

The simplest bases are ordered values with a way of combining them. Three of them recur.

- **Truth values.** Between two objects there is either an arrow or none, yes or no; combining is "and". A category enriched in truth values is an ordering (a preorder).
- **Distances.** Between two points there is a distance in [0, ∞]; combining is adding, and the composition law is the triangle inequality. [F. William Lawvere](#lawvere-1973), in ["Metric spaces, generalized logic, and closed categories"](#lawvere-1973) (1973), showed "that it is possible to regard a metric space as a (strong) category and that moreover by specializing the constructions and theorems of general category theory we can deduce a large part of general metric space theory". None of his results needed the usual further axioms (symmetry, finite distances, zero distance only between equal points); his example of a distance that is not symmetric is "work required to get from a to b in mountainous region X". In 2002 [he added](#lawvere-1973) that "the usually-given more restrictive definition was too hastily fixed", and that the connection is "more fruitful than a mere analogy, because it provides a sequence of mathematical theorems". The 1973 paper says "strong" or "V-valued" categories where his [1986 article](#lawvere-1986) and 2002 commentary say "enriched"; "generalized metric space" and "Lawvere metric space" are later names for such spaces.
- **Probabilities.** Between two objects there is a number in [0, 1]; combining is multiplying. Yes or no sits inside [0, 1] as 1 and 0.

Minus the logarithm turns probabilities into distances, and the step can be undone: "The function − ln : [0, 1] → [0, ∞] defines an isomorphism", so that the two pictures "have the same information, but the first emphasizes the probabilistic point of view while the second gives a geometric picture" ([Bradley](#bradley-2022), [Terilla](#bradley-2022) and [Vlassopoulos](#bradley-2022), 2021; [Dusko Pavlovic](#pavlovic-2012) states the same isomorphism in 2012). A probability near 1 becomes a short distance; probability 0 an infinite one. [Lawvere](#lawvere-1973)'s 2002 commentary places truth values inside distances in the same way: "true" as zero distance or "already achieved", "false" as infinite distance or "unattainably expensive".

## The enriched Yoneda lemma

The Yoneda lemma holds in enriched form. Each object is sent to its profile, its values to (or from) every object, and the lemma says nothing is lost: the value between two objects can be read off their profiles. Like the ordinary lemma it is an isomorphism, exact. With truth values it gives what [Lawvere](#lawvere-1973) (1973) calls Dedekind's representation of a poset by order ideals; with distances the embedding reduces, in [Lawvere](#lawvere-1986)'s words, to "the fact that A(−, a) is a distance-non-increasing real function for any point of any metric space A, and that the sup-distance between two such functions is equal to the distance between the given points" (["Taking categories seriously"](#lawvere-1986), 1986); with probabilities it is the theorem [Tai-Danae Bradley](#bradley-2022), [Terilla](#bradley-2022) and [Vlassopoulos](#bradley-2022) use to take a text's profile as its meaning (see [category theory of language](/positioning/subjects/c/ct/category-theory-of-language/)).

## Isbell conjugation and the nucleus

An object can be profiled in two directions: by the arrows into it and by the arrows out of it. Isbell conjugation turns a profile of the one kind into a profile of the other, and back. [Lawvere](#lawvere-1986) called it "an extremely fundamental construction in enriched category theory", and saw in it "the first step toward expressing the duality between space and quantity fundamental to mathematics" (1986). The construction goes back to John Isbell's work of the 1960s.

The same round trip exists for any table of values between two collections (a profunctor). The profiles it leaves unchanged are its fixed points; when the table's entries are yes or no, these are the formal concepts of formal concept analysis, each a class of items together with what they share. The fixed points go by several names. [Pavlovic](#pavlovic-2012), in ["Quantitative Concept Analysis"](#pavlovic-2012) (2012), calls them the nucleus, and generalises formal concept analysis from yes-or-no relations to graded ones. [Simon Willerton](#willerton-2013), for generalized metric spaces, calls the construction the Isbell completion (["Tight spans, Isbell completions and semi-tropical modules"](#willerton-2013), 2013); for an ordering it is the Dedekind–MacNeille completion. [Avery](#avery-2021) and [Tom Leinster](#avery-2021) call the case of a category's own arrows the reflexive completion (2021).

## References

- <span id="avery-2021"></span>**Avery, Tom** and [Tom Leinster](https://en.wikipedia.org/wiki/Tom_Leinster) (2021). [Isbell conjugacy and the reflexive completion](http://www.tac.mta.ca/tac/volumes/36/12/36-12abs.html). *Theory and Applications of Categories* 36(12): 306–347.
- <span id="bradley-2022"></span>**[Bradley, Tai-Danae](/positioning/persons/b/bradley-td/)**, [John Terilla](/positioning/persons/t/terilla/) and [Yiannis Vlassopoulos](/positioning/persons/v/vlassopoulos/) (2022). [An enriched category theory of language: from syntax to semantics](https://doi.org/10.1007/s44007-022-00021-2). *La Matematica* 1(2): 551–580. Open copy: [arXiv:2106.07890](https://arxiv.org/abs/2106.07890) (2021).
- <span id="eilenberg-1966"></span>**[Eilenberg, Samuel](/positioning/persons/e/eilenberg/)** and [G. Max Kelly](https://en.wikipedia.org/wiki/Max_Kelly) (1966). [Closed categories](https://doi.org/10.1007/978-3-642-99902-4_22). In S. Eilenberg, D. K. Harrison, S. MacLane and H. Röhrl (eds), *Proceedings of the Conference on Categorical Algebra (La Jolla 1965)*, 421–562. Berlin: Springer.
- <span id="kelly-1982"></span>**[Kelly, G. M.](https://en.wikipedia.org/wiki/Max_Kelly)** (1982). [*Basic Concepts of Enriched Category Theory*](http://www.tac.mta.ca/tac/reprints/articles/10/tr10.pdf). London Mathematical Society Lecture Note Series 64. Cambridge: Cambridge University Press (linked: the reprint in *Reprints in Theory and Applications of Categories* 10, 2005).
- <span id="lawvere-1973"></span>**[Lawvere, F. William](/positioning/persons/l/lawvere/)** (1973). [Metric spaces, generalized logic, and closed categories](https://doi.org/10.1007/BF02924844). *Rendiconti del Seminario Matematico e Fisico di Milano* 43: 135–166. [Open reprint](http://www.tac.mta.ca/tac/reprints/articles/1/tr1.pdf), with the author's commentary: *Reprints in Theory and Applications of Categories* 1 (2002).
- <span id="lawvere-1986"></span>**[Lawvere, F. William](/positioning/persons/l/lawvere/)** (1986). Taking categories seriously. *Revista Colombiana de Matemáticas* 20: 147–178. [Open reprint](http://www.tac.mta.ca/tac/reprints/articles/8/tr8.pdf): *Reprints in Theory and Applications of Categories* 8 (2005).
- <span id="mac-lane-1965"></span>**[Mac Lane, Saunders](/positioning/persons/m/mac-lane/)** (1965). [Categorical algebra](https://doi.org/10.1090/S0002-9904-1965-11234-4). *Bulletin of the American Mathematical Society* 71(1): 40–106.
- <span id="pavlovic-2012"></span>**Pavlovic, Dusko** (2012). [Quantitative concept analysis](https://doi.org/10.1007/978-3-642-29892-9_24). In *Formal Concept Analysis* (ICFCA 2012), Lecture Notes in Artificial Intelligence 7278, 260–277. Berlin: Springer.
- <span id="willerton-2013"></span>**Willerton, Simon** (2013). [Tight spans, Isbell completions and semi-tropical modules](http://www.tac.mta.ca/tac/volumes/28/22/28-22abs.html). *Theory and Applications of Categories* 28(22): 696–732.
