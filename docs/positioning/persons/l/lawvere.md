---
layout: default
lastmod: 2026-12-24
title: "F. William Lawvere (1937–2023)"
description: "F. William Lawvere, mathematician: sets described by maps, categories as a foundation, adjoint functors, the fixed-point theorem and elementary toposes."
summary: 'F. William Lawvere was the American mathematician who proposed category theory as a foundation for mathematics. He described sets by the maps between them instead of by their elements, theories as categories, and models as functors. In *adjoint functors*, pairs of translations of which each is the best possible way back for the other, he found a pattern that runs through mathematics and logic. His *fixed-point theorem* covers discoveries of Cantor, Russell, Gödel and Tarski. With Myles Tierney he created the theory of the *elementary topos*, a world with its own logic.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Lawvere

# F. William Lawvere (1937–2023)

{% include person-summary.html %}

[Lawvere](https://tildeweb.au.dk/au76680/MAG-143.pdf) was born in Muncie, Indiana, in 1937. He came to mathematics from the study of how materials move, and took his doctorate at Columbia in 1963 under [Samuel Eilenberg](/positioning/persons/e/eilenberg/). He worked in Zürich, in Chicago, at Dalhousie University in Halifax, in Denmark and in Italy, and from 1974 at Buffalo ([interview](#clementino-2007)). He died in Chapel Hill, North Carolina, in 2023.

---

## Foundations

[Category theory](/positioning/subjects/c/ct/) describes things by the *maps*, or arrows, between them and by how these are joined. Things with their arrows form a *category*, and a translation from one category to another that keeps the structure is a *functor*. Eilenberg and [Saunders Mac Lane](/positioning/persons/m/mac-lane/) had introduced the theory as a tool for comparing parts of mathematics. For Lawvere mathematics itself can be founded on it. With the work of [Alexander Grothendieck](/positioning/persons/g/grothendieck/), Daniel Kan, Peter Freyd and Lawvere it had become a field of its own by the early 1970s ([Marquis](#marquis-2019)).

**The elementary theory of the category of sets (ETCS)** describes sets by the maps between them ([1964](#lawvere-1964)). The usual theory of sets begins with what is an element of what. In it everything is a set, so that even the number π has elements, though no mathematician works with them ([Leinster](#leinster-2014)). Lawvere begins with maps between sets and the joining of maps. An element is then itself a map: a map from a set with a single thing in it picks out one thing in another set.

**The category of categories.** In a second foundation the basic things are categories and the functors between them, and every mathematical structure is to be built from these ([1966](#lawvere-1966)).

**Functorial semantics.** A theory, such as the laws of an algebra, can be written as a category. Whatever obeys the laws, a *model* of the theory, is then a functor from this category into sets ([thesis of 1963](#lawvere-1963)).

---

## Logic

**Adjoint functors.** Two functors are *adjoint* if each is the best possible way back for the other. Multiplying whole numbers by three, for example, cannot always be undone: 6 leads back to 2, but 7 to no whole number. From 7 there are two best ways back: to 3, whose triple is the first above it, and to 2, whose triple is the last below it ([Fong and Spivak](#fong-2019)). The concept is Daniel Kan's ([1958](#kan-1958)). Lawvere argued that it runs through mathematics and logic, and saw in this what a foundation should bring out: what is universal in mathematics, and not a ground on which everything stands ([1969a](#lawvere-1969)).

**The Formal and the Conceptual.** Mathematics calculates with formulas, and it has a picture of what the formulas are about. Lawvere calls the two sides the *Formal* and the *Conceptual*. He hoped that their relation, too, could be described by adjoint functors ([1969a](#lawvere-1969)).

**Quantifiers as adjoints.** In logic too, *and* and *if … then* are adjoint: something follows from Y and X together exactly when *if X, then this* follows from Y alone. *There is* and *for all* are likewise the two best ways back from substitution, the step of putting one thing for another in a statement ([1969a](#lawvere-1969)).

**Categorical logic.** Logical operations are in this way constructions in a category. With [Joachim Lambek](/positioning/persons/l/lambek/) and others Lawvere is one of the makers of this *categorical logic* ([Marquis](#marquis-2019)).

**Cartesian closed categories.** In a *cartesian closed* category there is for any two objects a further object that holds all maps from the one to the other. Functions can then be treated as things, as they are in logic and in programming. The concept is Lawvere's, and he used it in his paper on diagonal arguments ([1969b](#lawvere-1969b)).

**The fixed-point theorem.** If a collection holds every possible list of answers, with one answer for each member of the collection, then whatever one does to the answers leaves some answer as it is, a *fixed point* ([1969b](#lawvere-1969b)). Suppose that a book contains every possible list of yes and no, one on each page. Go down the pages, take the first answer of the first list, the second of the second and so on, and turn each round. The new list differs from every list in the book. This is Georg Cantor's *diagonal argument*. Lawvere showed that it is one case of his theorem: turning yes into no leaves no answer as it is, and so there is no such book. Under certain conditions [Bertrand Russell](/positioning/persons/r/russell/)'s paradox, [Kurt Gödel](/positioning/persons/g/godel/)'s incompleteness theorem and [Alfred Tarski](/positioning/persons/t/tarski/)'s theorem on truth follow in the same way. [Noson Yanofsky](#yanofsky-2003) (2003) added the halting problem and others.

---

## Space

**The elementary topos.** Grothendieck had introduced the *topos* in geometry. Lawvere and Myles Tierney found a few simple conditions for a more general notion, the *elementary topos* (1969–71, [1970](#lawvere-1970)). In such a topos one can do almost everything that one does with sets, but its things can vary with time or place. Whether something is there is then not simply true or false, but true from a certain time on, or in one place and not in another. The logic of such a world is usually *intuitionistic*: that something is either so or not so does not hold in general. For Lawvere logic and geometry are two sides of one thing, and geometry leads.

**Metric spaces as categories.** A space with distances, a *metric space*, is itself a kind of category, in which a number takes the place of the arrows between two points ([1973](#lawvere-1973)). The way from A through B to C is never shorter than the way straight from A to C. This has the form of the rule for joining arrows. The way there need not be as long as the way back. Such spaces are now called *Lawvere metric spaces*, and belong to [enriched category theory](/positioning/subjects/c/ct/enriched-category-theory/). In [1986](#lawvere-1986) he drew attention to a construction of John Isbell's, now called *Isbell conjugation*, as a first step towards the duality of space and quantity.

**Probabilistic mappings.** An arrow can also stand for chance: it then says not where one arrives but how probable each place is. Lawvere set this out in a manuscript of [1962](#lawvere-1962). It stands at the beginning of the work told under [probability and entropy](/positioning/subjects/c/ct/probability-and-entropy/).

---

## Criticism

**Sets without elements.** When Lawvere, still a student, spoke of his plan, Mac Lane said that one cannot do sets without elements. Lawvere answered later that he had never proposed this, only not to begin with them ([interview](#clementino-2007)). For [Tom Leinster](#leinster-2014) (2014) his theory is no rival to the theory of sets: it *is* a theory of sets, and says only what mathematicians use.

**What comes first.** [Solomon Feferman](#feferman-1977) (1977) objected to the category of categories as a foundation. Whoever speaks of arrows that can be joined must already understand what an operation and a collection are, and so these concepts come first.

**Existence.** The conditions for a category say what one would be like, and not that there is one, objected [Geoffrey Hellman](#hellman-2003) (2003). [Colin McLarty](#mclarty-2004) (2004) replied that Lawvere's axioms for sets do say that something exists.

---

## References

- <span id="clementino-2007"></span>**Clementino, Maria Manuel** and Jorge Picado (2007). [An interview with F. William Lawvere](http://www.mat.uc.pt/~picado/lawvere/interview.pdf). University of Coimbra.
- <span id="feferman-1977"></span>**[Feferman, Solomon](https://en.wikipedia.org/wiki/Solomon_Feferman)** (1977). [Categorical foundations and foundations of category theory](https://math.stanford.edu/~feferman/papers/Cat_founds.pdf). In R. E. Butts and J. Hintikka (eds), *Logic, Foundations of Mathematics, and Computability Theory*, 149–169. Dordrecht: Reidel.
- <span id="fong-2019"></span>**Fong, Brendan** and [David Spivak](https://en.wikipedia.org/wiki/David_Spivak) (2019). [*An Invitation to Applied Category Theory: Seven Sketches in Compositionality*](https://arxiv.org/abs/1803.05316). Cambridge: Cambridge University Press.
- <span id="hellman-2003"></span>**[Hellman, Geoffrey](https://en.wikipedia.org/wiki/Geoffrey_Hellman)** (2003). [Does category theory provide a framework for mathematical structuralism?](https://doi.org/10.1093/philmat/11.2.129) *Philosophia Mathematica* 11(2): 129–157.
- <span id="kan-1958"></span>**[Kan, Daniel M.](https://en.wikipedia.org/wiki/Daniel_Kan)** (1958). [Adjoint functors](https://doi.org/10.1090/S0002-9947-1958-0131451-0). *Transactions of the American Mathematical Society* 87(2): 294–329.
- <span id="lawvere-1962"></span>**Lawvere, F. William** (1962). [The category of probabilistic mappings, with applications to stochastic processes, statistics, and pattern recognition](https://lawverearchives.com/wp-content/uploads/2025/07/1962.probmap.pdf). Manuscript; published by the Lawvere Archive, 2025.
- <span id="lawvere-1963"></span>**Lawvere, F. William** (1963). Functorial semantics of algebraic theories. PhD thesis, Columbia University. [Open reprint](http://www.tac.mta.ca/tac/reprints/articles/5/tr5.pdf), with the author's comments: *Reprints in Theory and Applications of Categories* 5 (2004).
- <span id="lawvere-1964"></span>**Lawvere, F. William** (1964). [An elementary theory of the category of sets](https://doi.org/10.1073/pnas.52.6.1506). *Proceedings of the National Academy of Sciences* 52(6): 1506–1511. [Open reprint](http://www.tac.mta.ca/tac/reprints/articles/11/tr11.pdf) of the long version: *Reprints in Theory and Applications of Categories* 11 (2005).
- <span id="lawvere-1966"></span>**Lawvere, F. William** (1966). [The category of categories as a foundation for mathematics](https://doi.org/10.1007/978-3-642-99902-4_1). In *Proceedings of the Conference on Categorical Algebra, La Jolla 1965*, 1–20. Berlin: Springer.
- <span id="lawvere-1969"></span>**Lawvere, F. William** (1969a). [Adjointness in foundations](https://doi.org/10.1111/j.1746-8361.1969.tb01194.x). *Dialectica* 23(3/4): 281–296. [Open reprint](http://www.tac.mta.ca/tac/reprints/articles/16/tr16.pdf), with the author's commentary: *Reprints in Theory and Applications of Categories* 16 (2006).
- <span id="lawvere-1969b"></span>**Lawvere, F. William** (1969b). [Diagonal arguments and cartesian closed categories](https://doi.org/10.1007/BFb0080769). In *Category Theory, Homology Theory and their Applications II* (Lecture Notes in Mathematics 92), 134–145. Berlin: Springer. [Open reprint](http://www.tac.mta.ca/tac/reprints/articles/15/tr15.pdf), with the author's commentary: *Reprints in Theory and Applications of Categories* 15 (2006).
- <span id="lawvere-1970"></span>**Lawvere, F. William** (1970). [Quantifiers and sheaves](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf). In *Actes du Congrès International des Mathématiciens, Nice 1970*, vol. 1, 329–334. Paris: Gauthier-Villars.
- <span id="lawvere-1973"></span>**Lawvere, F. William** (1973). [Metric spaces, generalized logic, and closed categories](https://doi.org/10.1007/BF02924844). *Rendiconti del Seminario Matematico e Fisico di Milano* 43: 135–166. [Open reprint](http://www.tac.mta.ca/tac/reprints/articles/1/tr1.pdf), with the author's commentary: *Reprints in Theory and Applications of Categories* 1 (2002).
- <span id="lawvere-1986"></span>**Lawvere, F. William** (1986). Taking categories seriously. *Revista Colombiana de Matemáticas* 20: 147–178. [Open reprint](http://www.tac.mta.ca/tac/reprints/articles/8/tr8.pdf): *Reprints in Theory and Applications of Categories* 8 (2005).
- <span id="leinster-2014"></span>**[Leinster, Tom](https://en.wikipedia.org/wiki/Tom_Leinster)** (2014). [Rethinking set theory](https://arxiv.org/abs/1212.6543). *American Mathematical Monthly* 121(5): 403–415.
- <span id="marquis-2019"></span>**Marquis, Jean-Pierre** (2019). [Category theory](https://plato.stanford.edu/entries/category-theory/). *Stanford Encyclopedia of Philosophy* (first published 6 December 1996; substantive revision 29 August 2019).
- <span id="mclarty-2004"></span>**[McLarty, Colin](https://en.wikipedia.org/wiki/Colin_McLarty)** (2004). [Exploring categorical structuralism](https://doi.org/10.1093/philmat/12.1.37). *Philosophia Mathematica* 12(1): 37–53.
- <span id="yanofsky-2003"></span>**Yanofsky, Noson S.** (2003). [A universal approach to self-referential paradoxes, incompleteness and fixed points](https://arxiv.org/abs/math/0305282). *Bulletin of Symbolic Logic* 9(3): 362–386.
