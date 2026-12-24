---
layout: default
lastmod: 2026-12-24
title: "Samuel Eilenberg (1913–1998)"
description: "Samuel Eilenberg, mathematician: categories, functors, natural transformations, axioms for homology, homological algebra and automata."
summary: 'Samuel Eilenberg was the Polish-born American mathematician who with Saunders Mac Lane created *category theory*, a general theory of mathematical structures and the maps between them. They wanted to say exactly when a construction is *natural*, that is, needs no arbitrary choice. For this they defined *natural transformations*, for these *functors*, and for functors *categories*. With Norman Steenrod he stated what every theory of *homology*, which records the holes in a shape, must satisfy. With Henri Cartan he made *homological algebra* a field of its own, and later he put the algebraic theory of *automata* into a general form.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Eilenberg

# Samuel Eilenberg (1913–1998)

{% include person-summary.html %}

[Eilenberg](https://mathshistory.st-andrews.ac.uk/Biographies/Eilenberg/) was born in Warsaw in 1913 and took his doctorate there in 1936. In 1939 he went to the United States. At the University of Michigan he met [Saunders Mac Lane](/positioning/persons/m/mac-lane/), and the two wrote about fifteen papers together. From 1947 he was at Columbia University in New York, where [William Lawvere](/positioning/persons/l/lawvere/) took his doctorate with him in 1963. Most of his work he did with others. He died in New York in 1998.

---

## Category theory

**Category theory** is a general theory of mathematical structures and the maps between them. It began in *algebraic topology*, the study of shapes by means of algebra. Mathematicians in this field attach to each shape, called a *space*, something algebraic such as a group, and learn from the algebra about the shape. There were several ways of doing so, and often they gave the same result. Eilenberg and Mac Lane wanted to say when such an agreement is more than chance.

**A natural transformation** is a step from one construction to another that is made in the same way everywhere, without an arbitrary choice (mathematicians also say *canonical*), and fits with all the maps between the things. This was the notion that the two were after. An example comes from *vector spaces*, whose elements can be added and stretched. To each such space belongs another, its *dual*, and to that one again a dual. Between a space of finitely many dimensions and its double dual there is a match that needs no choice. To match it with its single dual one first has to choose axes ([Leinster](#leinster-2014)).

**A functor** leads from one kind of mathematical thing to another. It turns things into things and maps into maps, and keeps the way in which maps follow one another. The step from spaces to groups is an example. Functors were defined because a natural transformation leads from one functor to another. The two authors defined functors first for groups only ([1942](#eilenberg-1942)). They took the word from [Rudolf Carnap](/positioning/persons/c/carnap/), for whom it was a kind of sign and not a map.

**Categories** were defined last, so that one could say what a functor leads from and to. A category has *objects* and *morphisms*, or arrows, between them ([1945a](#eilenberg-1945)). Arrows that meet can be joined to one arrow (*composition*). If three are joined, it does not matter which two one joins first. And each object has an arrow to itself that changes nothing, the *identity*. The arrows need not be maps. Numbers form a category too, with an arrow from each number to every one that is not smaller. The whole concept was for the authors "essentially an auxiliary one" (quoted by [Marquis](#marquis-2019)). What became of it is told under [What is category theory?](/positioning/subjects/c/ct/what-is-category-theory/)

**General abstract nonsense** is Norman Steenrod's joking name for category theory, and the founders spread it themselves ([Colin McLarty and Joseph Rotman, both quoted on Wikipedia](https://en.wikipedia.org/wiki/Abstract_nonsense)). It is said of proofs that follow the arrows and never ask what the objects are. For about fifteen years the theory remained above all a convenient language, on [Marquis](#marquis-2019)'s account, and only then became a field of its own.

**Closed categories.** In some categories the arrows between two objects together form an object of the same category, as the maps between two sets form a set. With Max Kelly, Eilenberg worked out the theory of such categories in "Closed categories" ([1966](#eilenberg-1966)). This was one of the beginnings of [enriched category theory](/positioning/subjects/c/ct/enriched-category-theory/).

---

## Axioms and algebra

**The Eilenberg–Steenrod axioms** say what every theory of homology must satisfy, and not how to build it ([1945b](#eilenberg-1945b), [1952](#eilenberg-1952), with Norman Steenrod). *Homology* attaches to each space a series of groups, which roughly speaking record its holes in each dimension. There were many methods for this, and it was hard to see what they had in common. One axiom says that two maps must give the same algebra if the one can be bent gradually into the other. For spaces built from finitely many simple pieces the axioms settle the result, however one calculates it, once it is fixed for a single point. One of them says that a point has homology only in dimension zero. Soon afterwards theories were studied that do not satisfy it, such as *bordism* ([Hatcher](#hatcher-2002)).

**Homological algebra** uses the methods of homology as a part of pure algebra, without any spaces. Eilenberg and Henri Cartan gave the field its name in the book [*Homological Algebra*](#cartan-1956) (1956). Several separate theories became cases of one.

**Automata.** A *finite automaton* is a very simple machine that reads a word letter by letter, has only a limited number of states, and at the end says yes or no. Two states are enough to find out whether a word has an even number of *b*s. The theory of these machines had already been treated by algebra, and Eilenberg gave this approach a general form ([*Automata, Languages, and Machines*](#eilenberg-1974), 1974–76). His *variety theorem* says that certain classes of the languages which such machines recognise match one to one with classes of simple algebraic structures, the finite *monoids* ([Pin](#pin-2025)).

---

## References

- <span id="cartan-1956"></span>**[Cartan, Henri](https://en.wikipedia.org/wiki/Henri_Cartan)** and Samuel Eilenberg (1956). [*Homological Algebra*](https://doi.org/10.1515/9781400883844). Princeton: Princeton University Press.
- <span id="eilenberg-1942"></span>**Eilenberg, Samuel** and [Saunders Mac Lane](/positioning/persons/m/mac-lane/) (1942). [Natural isomorphisms in group theory](https://doi.org/10.1073/pnas.28.12.537). *Proceedings of the National Academy of Sciences* 28(12): 537–543.
- <span id="eilenberg-1945"></span>**Eilenberg, Samuel** and [Saunders Mac Lane](/positioning/persons/m/mac-lane/) (1945a). [General theory of natural equivalences](https://doi.org/10.1090/S0002-9947-1945-0013131-6). *Transactions of the American Mathematical Society* 58: 231–294.
- <span id="eilenberg-1945b"></span>**Eilenberg, Samuel** and [Norman Steenrod](https://en.wikipedia.org/wiki/Norman_Steenrod) (1945b). [Axiomatic approach to homology theory](https://doi.org/10.1073/pnas.31.4.117). *Proceedings of the National Academy of Sciences* 31(4): 117–120.
- <span id="eilenberg-1952"></span>**Eilenberg, Samuel** and [Norman Steenrod](https://en.wikipedia.org/wiki/Norman_Steenrod) (1952). [*Foundations of Algebraic Topology*](https://doi.org/10.1515/9781400877492). Princeton: Princeton University Press.
- <span id="eilenberg-1966"></span>**Eilenberg, Samuel** and [G. Max Kelly](https://en.wikipedia.org/wiki/Max_Kelly) (1966). [Closed categories](https://doi.org/10.1007/978-3-642-99902-4_22). In S. Eilenberg, D. K. Harrison, S. MacLane and H. Röhrl (eds), *Proceedings of the Conference on Categorical Algebra (La Jolla 1965)*, 421–562. Berlin: Springer.
- <span id="eilenberg-1974"></span>**Eilenberg, Samuel** (1974–76). *Automata, Languages, and Machines*, 2 vols. New York: Academic Press.
- <span id="hatcher-2002"></span>**[Hatcher, Allen](https://en.wikipedia.org/wiki/Allen_Hatcher)** (2002). [*Algebraic Topology*](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf). Cambridge: Cambridge University Press.
- <span id="leinster-2014"></span>**[Leinster, Tom](https://en.wikipedia.org/wiki/Tom_Leinster)** (2014). [*Basic Category Theory*](https://arxiv.org/abs/1612.09375). Cambridge: Cambridge University Press.
- <span id="marquis-2019"></span>**Marquis, Jean-Pierre** (2019). [Category theory](https://plato.stanford.edu/entries/category-theory/). *Stanford Encyclopedia of Philosophy* (first published 6 December 1996; substantive revision 29 August 2019).
- <span id="pin-2025"></span>**[Pin, Jean-Éric](https://en.wikipedia.org/wiki/Jean-%C3%89ric_Pin)** (2025). [*Mathematical Foundations of Automata Theory*](https://www.irif.fr/~jep/PDF/MPRI/MPRI.pdf). Lecture notes, version of 24 March 2025.
