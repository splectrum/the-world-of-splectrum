---
layout: default
lastmod: 2026-12-31
title: "Category Theory"
description: "Category theory, the mathematics of arrows: its core ideas, enriched and higher categories, probability and entropy, language, and where it is used."
index_name: "Category theory"
field: "mathematics"
summary: "Category theory is the branch of mathematics that studies structure through the relations between objects, drawn as arrows, and not through what is inside them."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Category Theory

# Category Theory

{% include subject-summary.html %}

Category theory began in the 1940s, when [Samuel Eilenberg](/positioning/persons/e/eilenberg/) and [Saunders Mac Lane](/positioning/persons/m/mac-lane/) studied shapes by means of algebra and wanted to say exactly when a construction is made in the same way everywhere. They drew every relation between things as an arrow, and it turned out that a great deal can be said by arrows alone. The theory has since been proposed as a foundation for mathematics, and it is used in logic, computing, physics, the theory of probability and the study of language.

**[What is category theory?](/positioning/subjects/c/ct/what-is-category-theory/)** What can one say about a thing if one looks only at its arrows? The core ideas, each with an example: the *category*, the *functor* and the *natural transformation*, *universal properties*, *adjoint functors*, *monads*, drawing with *string diagrams*, and the *Yoneda lemma*. Then [higher categories](/positioning/subjects/c/ct/what-is-category-theory/#higher-categories), which have arrows between arrows, and what it means there for two things to be equal.

**[Enriched category theory](/positioning/subjects/c/ct/enriched-category-theory/)** gives each arrow a value: yes or no, a distance, a probability. An order, or a space with distances, is then itself a kind of category. A thing is there known by its values, as the Yoneda lemma says. *Isbell conjugation* and the *nucleus* show what remains the same when one goes from things to what they share, and back.

**[Category theory of probability and entropy](/positioning/subjects/c/ct/probability-and-entropy/)** takes random steps as arrows. What matters then is what happens when one uncertain step follows another. In *Markov categories* one can also copy a value and discard it. *Entropy* is what is lost along an arrow, and *magnitude* a general measure of size, which meets the *diversity* of the ecologists.

**[Category theory of language](/positioning/subjects/c/ct/category-theory-of-language/)** follows three lines: grammar as a calculus of types, the meaning of a sentence put together along its grammar, and structure found in texts alone. The last raises the question whether meaning can be had from form.

---

## Where category theory is used

**Mathematics.** Much of the study of shapes and of modern algebraic geometry is written in the language of categories. A *topos* is a category in which one can work almost as one does with sets. It was introduced in geometry by [Alexander Grothendieck](/positioning/persons/g/grothendieck/), and became a setting for logic with [William Lawvere](/positioning/persons/l/lawvere/), who also described the sets themselves by the arrows between them ([1964](#lawvere-1964)). In some toposes the things vary with time or place, and the logic is not the usual one: a statement need not be either true or false.

**Logic and programming.** A proof leads from one statement to another, and a program from one kind of data to another. Both can be read as arrows. Under suitable rules proofs, programs and the arrows of a certain kind of category match one another, as told on the page on [Joachim Lambek](/positioning/persons/l/lambek/). [Eugenio Moggi](#moggi-1991) (1991) used [monads](/positioning/subjects/c/ct/what-is-category-theory/#core-ideas) to describe programs that do more than return a result, that may fail, for example, or ask for input. The programming language Haskell has [taken this over](#haskell-base).

**Physics.** Processes in nature follow one another and run side by side, and this is what the arrows of some categories do. [Samson Abramsky and Bob Coecke](#abramsky-2004) (2004) described the processes of quantum physics in this way, and Coecke and Aleks Kissinger tell quantum theory almost wholly in diagrams ([2017](#coecke-2017)). [Michael Atiyah](#atiyah-1988) (1988) took certain theories of fields as functors: to each space they attach a piece of algebra, and to each stretch of space and time that leads from one space to another a map between the two.

**Machine learning.** A neural network is put together from layers, and its training runs back through them. [Brendan Fong, David Spivak and Rémy Tuyéras](#fong-2019a) (2019) showed that the way networks are joined and the way they learn fit together as a functor. Others look for one theory of the many ways in which networks are built ([Bruno Gavranović and others](#gavranovic-2024), 2024).

**Applied category theory** is the name for work that carries these ideas into other sciences and into engineering. In databases, in electric circuits and in the design of machines one builds a whole from parts and wants to know what the parts say about it. [Fong and Spivak](#fong-2019b) (2019) introduce the field by such examples.

---

## Category theory as a foundation

**A language or a ground.** Is category theory a language for mathematics, or something on which mathematics can stand? That one can write the foundations of mathematics in it is hardly disputed any more, finds [Jean-Pierre Marquis](#marquis-2019). Whether they can also be justified in this way is for him the question that remains.

**Mathematical structuralism** is the view that mathematics is about structures and not about single things, as told under [mathematics as language](/positioning/subjects/l/language/formal-languages/mathematics-as-language/). Category theory has been proposed as its natural language. But it says only what a category would have to be like, and not that there is one, objects [Geoffrey Hellman](#hellman-2003) (2003). For [Steve Awodey](#awodey-2004) (2004) this is as it should be, since mathematics says what follows if certain conditions hold. More is told on the page on [Lawvere](/positioning/persons/l/lawvere/#criticism).

---

## References

- <span id="abramsky-2004"></span>**[Abramsky, Samson](https://en.wikipedia.org/wiki/Samson_Abramsky)** and [Bob Coecke](https://en.wikipedia.org/wiki/Bob_Coecke) (2004). [A categorical semantics of quantum protocols](https://doi.org/10.1109/LICS.2004.1319636). In *Proceedings of the 19th Annual IEEE Symposium on Logic in Computer Science*, 415–425.
- <span id="atiyah-1988"></span>**[Atiyah, Michael](https://en.wikipedia.org/wiki/Michael_Atiyah)** (1988). [Topological quantum field theory](https://doi.org/10.1007/BF02698547). *Publications Mathématiques de l'IHÉS* 68: 175–186.
- <span id="awodey-2004"></span>**[Awodey, Steve](https://en.wikipedia.org/wiki/Steve_Awodey)** (2004). [An answer to Hellman's question: "Does category theory provide a framework for mathematical structuralism?"](https://doi.org/10.1093/philmat/12.1.54). *Philosophia Mathematica* 12(1): 54–64.
- <span id="coecke-2017"></span>**[Coecke, Bob](https://en.wikipedia.org/wiki/Bob_Coecke)** and Aleks Kissinger (2017). [*Picturing Quantum Processes*](https://doi.org/10.1017/9781316219317). Cambridge: Cambridge University Press.
- <span id="haskell-base"></span>**Core Libraries Committee** (n.d.). [Control.Monad](https://hackage-content.haskell.org/package/base-4.22.1.0/docs/Control-Monad.html). Haskell `base` library documentation.
- <span id="fong-2019a"></span>**Fong, Brendan**, [David Spivak](https://en.wikipedia.org/wiki/David_Spivak) and Rémy Tuyéras (2019). [Backprop as functor: a compositional perspective on supervised learning](https://doi.org/10.1109/LICS.2019.8785665). In *2019 34th Annual ACM/IEEE Symposium on Logic in Computer Science (LICS)*, 1–13.
- <span id="fong-2019b"></span>**Fong, Brendan** and [David I. Spivak](https://en.wikipedia.org/wiki/David_Spivak) (2019). [*An Invitation to Applied Category Theory: Seven Sketches in Compositionality*](https://doi.org/10.1017/9781108668804). Cambridge: Cambridge University Press.
- <span id="gavranovic-2024"></span>**Gavranović, Bruno**, Paul Lessard, Andrew Dudzik, Tamara von Glehn, João G. M. Araújo and Petar Veličković (2024). [Position: categorical deep learning is an algebraic theory of all architectures](https://proceedings.mlr.press/v235/gavranovic24a.html). In *Proceedings of the 41st International Conference on Machine Learning* (PMLR 235), 15209–15241. Open copy: [arXiv:2402.15332](https://arxiv.org/abs/2402.15332).
- <span id="hellman-2003"></span>**[Hellman, Geoffrey](https://en.wikipedia.org/wiki/Geoffrey_Hellman)** (2003). [Does category theory provide a framework for mathematical structuralism?](https://doi.org/10.1093/philmat/11.2.129) *Philosophia Mathematica* 11(2): 129–157.
- <span id="lawvere-1964"></span>**[Lawvere, F. William](/positioning/persons/l/lawvere/)** (1964). [An elementary theory of the category of sets](https://doi.org/10.1073/pnas.52.6.1506). *Proceedings of the National Academy of Sciences* 52(6): 1506–1511. [Open reprint](http://www.tac.mta.ca/tac/reprints/articles/11/tr11.pdf) of the long version: *Reprints in Theory and Applications of Categories* 11 (2005).
- <span id="marquis-2019"></span>**Marquis, Jean-Pierre** (2019). [Category theory](https://plato.stanford.edu/entries/category-theory/). *Stanford Encyclopedia of Philosophy* (first published 6 December 1996; substantive revision 29 August 2019).
- <span id="moggi-1991"></span>**[Moggi, Eugenio](https://en.wikipedia.org/wiki/Eugenio_Moggi)** (1991). [Notions of computation and monads](https://doi.org/10.1016/0890-5401%2891%2990052-4). *Information and Computation* 93(1): 55–92.
