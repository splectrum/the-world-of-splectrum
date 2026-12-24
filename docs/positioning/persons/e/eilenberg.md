---
layout: default
lastmod: 2026-12-23
title: "Samuel Eilenberg (1913–1998)"
description: "Samuel Eilenberg, mathematician: things and arrows, translating one field into another, what natural means, and what a method must do."
summary: 'A Polish-born mathematician who with Saunders Mac Lane created category theory, introducing categories, functors and natural transformations. Known also for the Eilenberg-Steenrod axioms for homology, homological algebra with Henri Cartan, and automata theory and formal languages.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Eilenberg

# Samuel Eilenberg (1913–1998)

[Samuel Eilenberg](https://mathshistory.st-andrews.ac.uk/Biographies/Eilenberg/), the mathematician who with Saunders Mac Lane invented the language of categories, was born in Warsaw in 1913 and took his doctorate there in 1936. In 1939 he went to the United States. At the University of Michigan he met [Mac Lane](/positioning/persons/m/mac-lane/), and they wrote about fifteen papers together. From 1947 he was at Columbia University in New York. Most of his work he did with others. He died in New York in 1998.

---

## Things and arrows

One can study a thing by looking into it. One can also ask how one gets from it to others and back. In mathematics such a way is called a *map*. It takes each point of the one to a point of the other. If one map leads from A to B and another from B to C, one can take them one after the other, and so there is also one from A to C.

Eilenberg and Mac Lane saw that very much in mathematics can be said in this way ([1945](#eilenberg-1945)). There are some things, whatever they may be. There are arrows between them. Arrows that meet can be joined. If one joins three of them, it does not matter whether one begins with the first two or the last two. And each thing has an arrow to itself that changes nothing. This is all. They called it a *category*, with a word from Aristotle and Kant.

The arrows need not be maps at all. Take the numbers, and let there be an arrow from one to another if the second is not smaller. From 2 to 5 and from 5 to 9: so also from 2 to 9. This is a category too. (On what became of the idea see [What is category theory?](/positioning/subjects/c/ct/what-is-category-theory/).)

---

## From one field into another

There are categories of shapes and categories of numbers and groups. A *functor* leads from the one into the other. It turns the things of the one into things of the other, and the arrows into arrows, and what fits together remains together. The word comes from the philosopher [Rudolf Carnap](/positioning/persons/c/carnap/).

What is it good for? [Allen Hatcher](#hatcher-2002) compares functors to lanterns. They throw an image of a shape, and the image consists of algebra. An example: can one pull a drum's skin back on to its rim, without tearing it and without moving the rim? One feels that it cannot be done. But how does one prove it? Translate the question. The rim becomes the whole numbers, for one can go round it once, twice or as often as one likes. The skin becomes a single nought, for on it every loop can be drawn together. If one could pull it back, one would have to get from all the numbers to nought and from nought back to all the numbers. This cannot be. So neither can the other ([John Baez and Aaron Lauda](https://arxiv.org/abs/0908.2469) give the example, for a disc and its edge).

---

## What was it all for?

The word *category* was only a help, they write in 1945. What they really wanted was the third thing. There were several ways of getting from a shape to its algebra, and they often gave the same result. But it is one thing that two results happen to be alike. It is another that they are alike *naturally*, so that they stay in step whatever one does. How can this be said exactly?

Take a very simple case ([Jean-Pierre Marquis](#marquis-2019) uses it). From every thing one can make the box that holds only this thing. One does it in every set in the same way, and has nothing to choose. If one now has a map, one can first pack and then map, or first map and then pack. The result is the same. This is a *natural transformation*. It leads from one functor to another, and it goes together with every arrow.

---

## What it must be able to do

**Many roads, one description.** To count the holes in a shape there were many methods, and it was hard to see what they had in common. With Norman Steenrod he did not add another. They wrote down what every such method must achieve ([1945](#eilenberg-1945b); [the book](#eilenberg-1952), 1952). If one can bend one map gradually into another, for instance, the algebra must be the same. For a wide class of shapes this settles the result, however one calculates. One of the conditions says that a single point has no holes. Soon afterwards people studied a method that does not meet it, called *bordism* ([Hatcher](#hatcher-2002)).

**Algebra by itself.** With Henri Cartan he took these calculations out of the study of shapes ([*Homological Algebra*](#cartan-1956), 1956). Now they could be used wherever there is algebra. A reviewer, Gerhard Hochschild, saw in it something general. One used to study how a thing is built. Now one also studies how it behaves under the maps to others.

**Arrows as things.** With Max Kelly he described categories in which the arrows between two things together form such a thing again ([1966](#eilenberg-1966)). This was one of the beginnings of [enriched category theory](/positioning/subjects/c/ct/enriched-category-theory/).

**Machines that read.** Later he turned to very simple machines ([*Automata, Languages, and Machines*](#eilenberg-1974), from 1974). Such a machine reads a word letter by letter and has only a few states in which it can be. At the end it says yes or no. Can it find out whether there is an even number of *b*s in the word? Two states are enough. Each *b* moves it from the one to the other. Eilenberg showed that whole families of such tasks correspond exactly to families of algebraic structures.

---

## Critics

**General abstract nonsense.** This is what Steenrod called it, his own companion, and Eilenberg and Mac Lane themselves spread the word. They were laughing at themselves; it was no attack. It is said of proofs that follow the arrows and never ask what the things are. But the question behind it was meant seriously. The man who had to judge the paper of 1945 was sceptical at first, [Lawvere](/positioning/persons/l/lawvere/) tells. For about fifteen years it remained a convenient language. Only then did it become a field of its own.

**What must one know already?** Whoever explains what a category is speaks of a *collection* of things and of an *operation* that joins arrows. So one must understand these two beforehand, says the logician [Solomon Feferman](#feferman-1977) (1977). Then the arrows cannot be the beginning. This is aimed at those who wanted to build all mathematics on categories. In 1945 the two had claimed nothing of the kind. The dispute is told with [Lawvere](/positioning/persons/l/lawvere/).

---

## References

- <span id="cartan-1956"></span>**[Cartan, Henri](https://en.wikipedia.org/wiki/Henri_Cartan)** and Samuel Eilenberg (1956). [*Homological Algebra*](https://doi.org/10.1515/9781400883844). Princeton: Princeton University Press.
- <span id="eilenberg-1945"></span>**Eilenberg, Samuel** and [Saunders Mac Lane](/positioning/persons/m/mac-lane/) (1945). [General theory of natural equivalences](https://doi.org/10.1090/S0002-9947-1945-0013131-6). *Transactions of the American Mathematical Society* 58: 231–294.
- <span id="eilenberg-1945b"></span>**Eilenberg, Samuel** and [Norman Steenrod](https://en.wikipedia.org/wiki/Norman_Steenrod) (1945). [Axiomatic approach to homology theory](https://doi.org/10.1073/pnas.31.4.117). *Proceedings of the National Academy of Sciences* 31(4): 117–120.
- <span id="eilenberg-1952"></span>**Eilenberg, Samuel** and [Norman Steenrod](https://en.wikipedia.org/wiki/Norman_Steenrod) (1952). [*Foundations of Algebraic Topology*](https://doi.org/10.1515/9781400877492). Princeton: Princeton University Press.
- <span id="eilenberg-1966"></span>**Eilenberg, Samuel** and [G. Max Kelly](https://en.wikipedia.org/wiki/Max_Kelly) (1966). [Closed categories](https://doi.org/10.1007/978-3-642-99902-4_22). In S. Eilenberg, D. K. Harrison, S. MacLane and H. Röhrl (eds), *Proceedings of the Conference on Categorical Algebra (La Jolla 1965)*, 421–562. Berlin: Springer.
- <span id="eilenberg-1974"></span>**Eilenberg, Samuel** (1974–76). *Automata, Languages, and Machines*, 2 vols. New York: Academic Press.
- <span id="feferman-1977"></span>**[Feferman, Solomon](https://en.wikipedia.org/wiki/Solomon_Feferman)** (1977). [Categorical foundations and foundations of category theory](https://math.stanford.edu/~feferman/papers/Cat_founds.pdf). In R. E. Butts and J. Hintikka (eds), *Logic, Foundations of Mathematics, and Computability Theory*, 149–169. Dordrecht: Reidel.
- <span id="hatcher-2002"></span>**[Hatcher, Allen](https://en.wikipedia.org/wiki/Allen_Hatcher)** (2002). [*Algebraic Topology*](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf). Cambridge: Cambridge University Press.
- <span id="marquis-2019"></span>**Marquis, Jean-Pierre** (2019). [Category theory](https://plato.stanford.edu/entries/category-theory/). *Stanford Encyclopedia of Philosophy* (first published 6 December 1996; substantive revision 29 August 2019).
