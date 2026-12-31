---
layout: default
lastmod: 2026-12-31
title: "What Is Category Theory?"
description: "The core ideas of category theory: categories, functors, natural transformations, universal properties, adjoints, the Yoneda lemma, higher categories."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Category Theory](/positioning/subjects/c/ct/) > What Is Category Theory?

# What Is Category Theory?

Usually one describes a mathematical thing by what is in it: a set by its elements, a shape by its points. Category theory leaves the inside alone and looks at how a thing is related to others of its kind. Each relation is drawn as an arrow, also called a *morphism*. How much can be said about a thing by its arrows only? As it turns out, everything that does not depend on how the thing happens to be built.

---

## Origins

Category theory came out of *algebraic topology*, the study of shapes by means of algebra. In the 1940s [Samuel Eilenberg](/positioning/persons/e/eilenberg/) and [Saunders Mac Lane](/positioning/persons/m/mac-lane/) wanted to say exactly when a construction is *natural*: made in the same way everywhere, without an arbitrary choice ([1942](#eilenberg-1942); [1945](#eilenberg-1945)). For this they needed *functors*, which carry one field into another, and for functors *categories*. So what now gives the theory its name came last, as a help.

For about fifteen years it was mainly a language in which other results could be put. Then it grew into a field of its own ([Jean-Pierre Marquis](#marquis-2019)). [Alexander Grothendieck](/positioning/persons/g/grothendieck/) showed that one proof about a kind of category can do the work of many ([1957](#grothendieck-1957)), and Daniel Kan found that functors can come in pairs, the *adjoint functors* ([1958](#kan-1958)). In the 1960s [William Lawvere](/positioning/persons/l/lawvere/) proposed it as a foundation for mathematics. Most mathematicians still take the theory of sets for that.

---

## Core ideas

**A category** consists of *objects* and of arrows between them. Two arrows can be joined if the second begins where the first ends, and joining them gives an arrow again. If three are joined, it does not matter which two are joined first. Every object also has an arrow to itself that changes nothing. The first example is sets, with the functions between them as arrows. But an arrow need not be a function. The numbers form a category if one draws an arrow from each number to every number that is not smaller.

**A functor** leads from one category to another. It sends objects to objects and arrows to arrows, and it respects how arrows are joined. In this way a question in one field can be carried into another. In topology one attaches to each shape a *group*, a system of things that can be combined and undone, and to each map between shapes a map between their groups. What is hard to see in the shape can then sometimes be calculated in the group.

**A natural transformation** leads from one functor to another. For each object it has an arrow, and these arrows fit with all the others. Turning a list round is an example. One can do so with a list of numbers or of words in the same way, without looking at what is in it. And whether one first doubles every number in the list and then turns it round, or the other way about, the result is the same.

**Isomorphism.** Two objects are *isomorphic* if arrows lead from each to the other that undo one another. Category theory does not tell such objects apart. A set of three apples and a set of three pears are different sets, but every map out of the one has its counterpart out of the other.

**Universal properties.** An object can be defined by what it does for all the others. The pairs that can be made from two sets are an example, their *product*. One can say what it consists of. But one can also say this: an arrow into the product is the same as two arrows, one into each of the two sets. By this alone the product is fixed, up to isomorphism, and the same words then serve for groups, for shapes, and even for statements, where the product is *and*. [Mac Lane](/positioning/persons/m/mac-lane/) defined it in this way in [1950](#mac-lane-1950). Constructions of this kind are called *limits*. For [Tom Leinster](#leinster-2014) (2014) universal properties are what category theory is mostly about.

**Duality.** Turn all the arrows of a category round, and one has a category again. So every concept has a partner, and whoever has proved something about the one has also proved something about the other. The partner of the product is the *sum*, in which two sets are put side by side: an arrow *out of* it is the same as two arrows, one out of each. The partners of the limits are the *colimits*.

**Adjoint functors.** Not every step can be undone, but often there is a best way back. Multiply whole numbers by three. From 6 one gets back to 2, but from 7 to no whole number. There are two best ways: to 3, whose triple is the first above 7, and to 2, whose triple is the last below it ([Fong and Spivak](#fong-2019b), 2019). Two functors that stand to one another as such a step and its best way back are *adjoint*. A product, a sum, and *if … then* in logic can all be described in this way. Lawvere made the idea the centre of his view of mathematics, as told on [Lawvere's page](/positioning/persons/l/lawvere/#logic).

**A monad** adds something to each object, and can turn a double addition into a single one. Take lists. Every thing can be made into a list with only this thing in it, and a list of lists can be run together into one list. In the same way a chance over chances is again a chance ([the Giry monad](/positioning/subjects/c/ct/probability-and-entropy/#random-processes-as-arrows)). What programming has made of this is told under [logic and programming](/positioning/subjects/c/ct/#where-category-theory-is-used).

**Monoidal categories and string diagrams.** Following a recipe, as in an example of [Fong and Spivak](#fong-2019b)'s, one can make the crust while someone else makes the filling, and then put the two together. Such steps can be joined one after the other and also side by side. In a *monoidal category* the arrows allow both. One draws them as boxes with strings between them, a *string diagram*, and pulling a string straight, or sliding a box along it, is then a step of a proof ([Peter Selinger](#selinger-2011), 2011). Such diagrams are used for [chance](/positioning/subjects/c/ct/probability-and-entropy/#markov-categories), for [sentences](/positioning/subjects/c/ct/category-theory-of-language/#composing-meaning-along-a-grammar) and in quantum physics.

**The Yoneda lemma** tells what can be learned about an object from its arrows. Collect all the arrows that lead into it, from everywhere. From this collection the object can be found again, up to isomorphism: two objects into which the same arrows lead, joined in the same way, are isomorphic. The numbers show it in small. Whoever knows which numbers are not larger than a certain number knows the number. Strictly speaking this is a consequence of the lemma. The lemma itself says exactly what all the natural ways are to go from such a collection to something else ([Leinster](#leinster-2014), 2014).

---

## Higher categories

**Arrows between arrows.** A natural transformation is an arrow between two functors, which are themselves arrows. A *2-category* has objects, arrows, and arrows between arrows. One can go on: an *n-category* has *n* such levels, and an *∞-category* never stops. A path from one place to another shows what this is good for. Two paths can be bent into one another, and this can itself be done in several ways.

**Equivalence.** The higher one goes, the less often two things are strictly equal. Two sets are the same for most purposes if they are isomorphic, and two categories already if they are only *equivalent*: going over and back leads to something isomorphic to where one began. What should count as sameness depends on the level ([Leinster](#leinster-2014), 2014).

**Homotopy type theory** builds this into the foundations. It is a *type theory*, a language in which every thing has a type and which a computer can check. The statement that *a* equals *b* is here itself a type, and what belongs to it are the ways in which the two are the same. One can picture *a* and *b* as points and each such way as a path between them ([Steve Awodey and Michael Warren](#awodey-2009), 2009). The *univalence axiom* of Vladimir Voevodsky says that to be identical and to be equivalent come to the same ([2013](#univalent-2013)).

**One way or several to be equal.** In the usual theory of sets two things are equal in one way or not at all. In homotopy type theory they can be equal in several. What mathematicians mean lies between the two, finds [Kevin Buzzard](#buzzard-2024) (2024), when they write an equals sign between things that match in one natural way. The first is for him too strict, since such things are often built differently, and the second too loose.

---

## References

- <span id="awodey-2009"></span>**[Awodey, Steve](https://en.wikipedia.org/wiki/Steve_Awodey)** and Michael A. Warren (2009). [Homotopy theoretic models of identity types](https://doi.org/10.1017/S0305004108001783). *Mathematical Proceedings of the Cambridge Philosophical Society* 146(1): 45–55.
- <span id="buzzard-2024"></span>**[Buzzard, Kevin](https://en.wikipedia.org/wiki/Kevin_Buzzard)** (2024). [Grothendieck's use of equality](https://arxiv.org/abs/2405.10387). Preprint, arXiv:2405.10387.
- <span id="eilenberg-1942"></span>**[Eilenberg, Samuel](/positioning/persons/e/eilenberg/)** and [Saunders Mac Lane](/positioning/persons/m/mac-lane/) (1942). [Natural isomorphisms in group theory](https://doi.org/10.1073/pnas.28.12.537). *Proceedings of the National Academy of Sciences* 28(12): 537–543.
- <span id="eilenberg-1945"></span>**[Eilenberg, Samuel](/positioning/persons/e/eilenberg/)** and [Saunders Mac Lane](/positioning/persons/m/mac-lane/) (1945). [General theory of natural equivalences](https://doi.org/10.1090/S0002-9947-1945-0013131-6). *Transactions of the American Mathematical Society* 58: 231–294.
- <span id="fong-2019b"></span>**Fong, Brendan** and [David I. Spivak](https://en.wikipedia.org/wiki/David_Spivak) (2019). [*An Invitation to Applied Category Theory: Seven Sketches in Compositionality*](https://doi.org/10.1017/9781108668804). Cambridge: Cambridge University Press.
- <span id="grothendieck-1957"></span>**[Grothendieck, Alexander](/positioning/persons/g/grothendieck/)** (1957). [Sur quelques points d'algèbre homologique](https://doi.org/10.2748/tmj/1178244839). *Tôhoku Mathematical Journal* 9(2): 119–221.
- <span id="kan-1958"></span>**[Kan, Daniel M.](https://en.wikipedia.org/wiki/Daniel_Kan)** (1958). [Adjoint functors](https://doi.org/10.1090/S0002-9947-1958-0131451-0). *Transactions of the American Mathematical Society* 87(2): 294–329.
- <span id="leinster-2014"></span>**[Leinster, Tom](https://en.wikipedia.org/wiki/Tom_Leinster)** (2014). [*Basic Category Theory*](https://arxiv.org/abs/1612.09375). Cambridge: Cambridge University Press.
- <span id="mac-lane-1950"></span>**[Mac Lane, Saunders](/positioning/persons/m/mac-lane/)** (1950). [Duality for groups](https://doi.org/10.1090/S0002-9904-1950-09427-0). *Bulletin of the American Mathematical Society* 56(6): 485–516.
- <span id="marquis-2019"></span>**Marquis, Jean-Pierre** (2019). [Category theory](https://plato.stanford.edu/entries/category-theory/). *Stanford Encyclopedia of Philosophy* (first published 6 December 1996; substantive revision 29 August 2019).
- <span id="selinger-2011"></span>**Selinger, Peter** (2011). [A survey of graphical languages for monoidal categories](https://arxiv.org/abs/0908.3347). In Bob Coecke (ed.), *New Structures for Physics*, 289–355. Berlin: Springer.
- <span id="univalent-2013"></span>**The Univalent Foundations Program** (2013). [*Homotopy Type Theory: Univalent Foundations of Mathematics*](https://homotopytypetheory.org/book/). Princeton: Institute for Advanced Study. The axiom is [Vladimir Voevodsky](https://en.wikipedia.org/wiki/Vladimir_Voevodsky)'s.
