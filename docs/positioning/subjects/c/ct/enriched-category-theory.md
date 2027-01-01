---
layout: default
lastmod: 2026-12-31
title: "Enriched Category Theory"
description: "Categories whose arrows carry values, such as distances or probabilities: metric spaces, the enriched Yoneda lemma, Isbell conjugation, the nucleus."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Category Theory](/positioning/subjects/c/ct/) > Enriched Category Theory

# Enriched Category Theory

A category consists of things and of the arrows between them. From one thing to another there may be no arrow, one or many, and no more is said of them. Often there is more to say: how far the one is from the other, how probable, or how much work the way costs. *Enriched* category theory puts something of this kind in the place of the arrows between two objects. What is put there comes from a chosen *base*, and the base must say how two of its values are combined when one way follows another. It is itself a [monoidal category](/positioning/subjects/c/ct/what-is-category-theory/#core-ideas). The idea arose in the 1960s, when [Saunders Mac Lane](/positioning/persons/m/mac-lane/) ([1965](#mac-lane-1965)) and, a year later, [Samuel Eilenberg](/positioning/persons/e/eilenberg/) and [Max Kelly](#eilenberg-1966) (1966) saw that between two objects there is often more than a mere collection of arrows. Much of category theory can be carried over ([Kelly](#kelly-1982), 1982).

---

## Values on the arrows

**Yes or no.** In the simplest case the value says only whether there is a way. Two ways one after the other give a way if there is the first *and* the second. What comes out is an *order*: if A comes before B and B before C, then A comes before C.

**Distances.** Here a number says how far it is from one point to another, and one combines by adding. The way from A through B to C is never shorter than the way straight from A to C. This well-known rule about distances has the form of the rule for joining arrows. So a space with distances, a *metric space*, is an enriched category, as [William Lawvere](/positioning/persons/l/lawvere/) showed ([1973](#lawvere-1973)). Usually one also asks that it be as far back as it is there. Lawvere drops this. In the mountains it costs more work to go up than to come down, and such a thing too can be treated as a distance.

**Probabilities.** Here the value lies between 0 and 1, and one combines by multiplying. If a word follows another in half of all cases, and a third follows these two in half of the cases again, then all three follow one another in a quarter of the cases in which the first word stands.

**From probabilities to distances.** The *logarithm* turns multiplying into adding. If one takes the logarithm of a probability, with a minus sign before it, a probability near 1 becomes a short distance, a small one a long distance, and what cannot happen lies infinitely far away. The step can be undone. So the two pictures say the same, once as chance and once as geometry ([Dusko Pavlovic](#pavlovic-2012), 2012; [Tai-Danae Bradley and others](#bradley-2022), 2022).

**More than a number.** What stands between two objects can also be a whole structure. If a whole category stands there, with arrows between arrows, one has a *2-category*, the first of the [higher categories](/positioning/subjects/c/ct/what-is-category-theory/#higher-categories). Ordinary categories are the case in which a mere set stands there ([Kelly](#kelly-1982), 1982).

---

## The enriched Yoneda lemma

**The profile.** In an ordinary category an object is known, up to isomorphism, by the arrows that lead into it (the [Yoneda lemma](/positioning/subjects/c/ct/what-is-category-theory/#core-ideas)). In an enriched category it is known by its values: for each other object, the value of the way from there to here. Mathematicians call such a list a *presheaf*. A plainer word for it is the *profile* of the object. The ways from here to there do as well, and give a second profile. Nothing is lost if one puts the profile in the place of the object, for the value between two objects can be read off their profiles.

**In the three cases.** In an order, an element is known by all that comes before it. In a space with distances, a point is known by its distances from all the others. Compare two points by their lists: the greatest difference between the lists is exactly the distance between the points ([Lawvere](#lawvere-1986), 1986). With probabilities one takes the second profile: a text is known by how probable each of its continuations is. This is where the [category theory of language](/positioning/subjects/c/ct/category-theory-of-language/#the-enriched-category-of-texts) begins.

---

## Isbell conjugation and the nucleus

**There and back.** One can look at an object from two sides: by what leads into it and by what leads out of it. *Isbell conjugation*, after [John Isbell](#isbell-1966), turns a profile of the one kind into a profile of the other, and back again. What comes back need not be what one began with. Where it is, one has found something that its two sides fix completely.

**From things to what they share.** The same can be done with any table. Let the rows be animals and the columns what they can do, with a yes or a no in each place. Take a swallow and a bat, and write down all that both can do. Then take all animals that can do all of this. There may be more of them than two. If one goes round again nothing changes any more. Such a class, together with what its members share, is called a *formal concept* ([Rudolf Wille](#wille-1982), 1982). Each half fixes the other.

**The nucleus** of the table consists of all that the round trip leaves as it is. In a table with yes and no these are the formal concepts. But numbers can stand there too, for how well or how often something fits, and then the nucleus consists of concepts that hold more or less ([Pavlovic](#pavlovic-2012), 2012).

**Completion.** The table can also compare the objects of a category with one another. The nucleus then contains the objects themselves and, besides them, what was missing between them. Between the fractions there are gaps, for example where the square root of 2 should be. The round trip applied to the order of the fractions fills them, and the real numbers come out, with one point added at each end. For spaces with distances [Simon Willerton](#willerton-2013) (2013) has studied it, for categories in general [Tom Avery and Tom Leinster](#avery-2021) (2021).

---

## References

- <span id="avery-2021"></span>**Avery, Tom** and [Tom Leinster](https://en.wikipedia.org/wiki/Tom_Leinster) (2021). [Isbell conjugacy and the reflexive completion](http://www.tac.mta.ca/tac/volumes/36/12/36-12abs.html). *Theory and Applications of Categories* 36(12): 306–347.
- <span id="bradley-2022"></span>**[Bradley, Tai-Danae](/positioning/persons/b/bradley-td/)**, [John Terilla](/positioning/persons/t/terilla/) and [Yiannis Vlassopoulos](/positioning/persons/v/vlassopoulos/) (2022). [An enriched category theory of language: from syntax to semantics](https://doi.org/10.1007/s44007-022-00021-2). *La Matematica* 1(2): 551–580. Open copy: [arXiv:2106.07890](https://arxiv.org/abs/2106.07890) (2021).
- <span id="eilenberg-1966"></span>**[Eilenberg, Samuel](/positioning/persons/e/eilenberg/)** and [G. Max Kelly](https://en.wikipedia.org/wiki/Max_Kelly) (1966). [Closed categories](https://doi.org/10.1007/978-3-642-99902-4_22). In S. Eilenberg, D. K. Harrison, S. MacLane and H. Röhrl (eds), *Proceedings of the Conference on Categorical Algebra (La Jolla 1965)*, 421–562. Berlin: Springer.
- <span id="isbell-1966"></span>**[Isbell, John R.](https://en.wikipedia.org/wiki/John_R._Isbell)** (1966). [Structure of categories](https://doi.org/10.1090/S0002-9904-1966-11541-0). *Bulletin of the American Mathematical Society* 72(4): 619–655.
- <span id="kelly-1982"></span>**[Kelly, G. M.](https://en.wikipedia.org/wiki/Max_Kelly)** (1982). [*Basic Concepts of Enriched Category Theory*](http://www.tac.mta.ca/tac/reprints/articles/10/tr10.pdf). London Mathematical Society Lecture Note Series 64. Cambridge: Cambridge University Press (linked: the reprint in *Reprints in Theory and Applications of Categories* 10, 2005).
- <span id="lawvere-1973"></span>**[Lawvere, F. William](/positioning/persons/l/lawvere/)** (1973). [Metric spaces, generalized logic, and closed categories](https://doi.org/10.1007/BF02924844). *Rendiconti del Seminario Matematico e Fisico di Milano* 43: 135–166. [Open reprint](http://www.tac.mta.ca/tac/reprints/articles/1/tr1.pdf), with the author's commentary: *Reprints in Theory and Applications of Categories* 1 (2002).
- <span id="lawvere-1986"></span>**[Lawvere, F. William](/positioning/persons/l/lawvere/)** (1986). Taking categories seriously. *Revista Colombiana de Matemáticas* 20: 147–178. [Open reprint](http://www.tac.mta.ca/tac/reprints/articles/8/tr8.pdf): *Reprints in Theory and Applications of Categories* 8 (2005).
- <span id="mac-lane-1965"></span>**[Mac Lane, Saunders](/positioning/persons/m/mac-lane/)** (1965). [Categorical algebra](https://doi.org/10.1090/S0002-9904-1965-11234-4). *Bulletin of the American Mathematical Society* 71(1): 40–106.
- <span id="pavlovic-2012"></span>**Pavlovic, Dusko** (2012). [Quantitative concept analysis](https://doi.org/10.1007/978-3-642-29892-9_24). In *Formal Concept Analysis* (ICFCA 2012), Lecture Notes in Artificial Intelligence 7278, 260–277. Berlin: Springer.
- <span id="wille-1982"></span>**[Wille, Rudolf](https://en.wikipedia.org/wiki/Rudolf_Wille)** (1982). [Restructuring lattice theory: an approach based on hierarchies of concepts](https://doi.org/10.1007/978-94-009-7798-3_15). In Ivan Rival (ed.), *Ordered Sets*: 445–470. Dordrecht: Reidel.
- <span id="willerton-2013"></span>**Willerton, Simon** (2013). [Tight spans, Isbell completions and semi-tropical modules](http://www.tac.mta.ca/tac/volumes/28/22/28-22abs.html). *Theory and Applications of Categories* 28(22): 696–732.
