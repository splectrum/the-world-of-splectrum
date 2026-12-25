---
layout: default
lastmod: 2026-12-22
title: "Category Theory"
description: "The branch of mathematics that studies structure through relationships: what it is, enriched and higher categories, probability, language, where it lives."
index_name: "Category theory"
field: "mathematics"
summary: "Category theory is the branch of mathematics that studies structure through relationships rather than through internal composition: objects are known by their arrows, and the Yoneda lemma says an object is determined, up to isomorphism, by its relationships to all the others. It is used across mathematics, logic, computer science and theoretical physics, and increasingly in linguistics and philosophy."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Category Theory

# Category Theory

{% include subject-summary.html %}

Where set theory begins with elements and their membership, category theory begins with arrows: the ways objects relate to one another.

## What is category theory?

- **[What is category theory?](/positioning/subjects/c/ct/what-is-category-theory/)** — its origins with Eilenberg and Mac Lane in the 1940s, and the core ideas: categories, functors, natural transformations and the Yoneda lemma.

## Enriched category theory

- **[Enriched category theory](/positioning/subjects/c/ct/enriched-category-theory/)** — categories whose arrows carry values from a chosen base: truth values (orderings), distances (Lawvere's metric spaces, 1973), probabilities. Its origins in the 1960s and Kelly's book (1982), the enriched Yoneda lemma, and Isbell conjugation with its fixed points, the nucleus.

## Probability and entropy

- **[Probability and entropy](/positioning/subjects/c/ct/probability-and-entropy/)** — random processes as arrows (Lawvere, Giry), Markov categories for statistics (Fritz), Shannon entropy as the only well-behaved measure of information loss (Baez, Fritz and Leinster), and magnitude, a size of categories that meets diversity and entropy (Leinster).

## Higher categories

- **[Higher categories](/positioning/subjects/c/ct/what-is-category-theory/#higher-categories)** — arrows between arrows, iterated: 2-categories, n-categories, ∞-categories; and homotopy type theory, where identity itself has structure and Voevodsky's univalence axiom widens identity to coincide with equivalence.

## Category theory of language

- **[Category theory of language](/positioning/subjects/c/ct/category-theory-of-language/)** — three lines: grammar as a calculus of types (Lambek), meaning composed along a grammar (DisCoCat), and structure from text statistics alone (Bradley, Terilla, Vlassopoulos, Gastaldi): the enriched category of texts, formal concepts from the nucleus, and the structuralist claim with the view it argues against.

## Where it lives now

Category theory is now a common tool across mathematics and theoretical computer science, and is applied well beyond them.

**Mathematics.** Algebraic topology, homological algebra and algebraic geometry are written in its language. Toposes, introduced by [Grothendieck](/positioning/persons/g/grothendieck/) in algebraic geometry and axiomatised by [Lawvere](/positioning/persons/l/lawvere/) and Myles Tierney around 1970, behave both like universes of sets and like generalised spaces; with Lawvere's [axioms for the category of sets](#lawvere-1964) (1964) they give category-theoretic foundations for mathematics, an alternative that has not displaced set theory as the working foundation. For arrows between arrows and homotopy type theory, see [higher categories](/positioning/subjects/c/ct/what-is-category-theory/#higher-categories).

**Logic and computer science.** Logical operations become categorical constructions, the quantifiers as adjoint functors (Lawvere). [Joachim Lambek](#lambek-1980) ([1980](#lambek-1980); with P. J. Scott, [1986](#lambek-1986)) showed that typed lambda calculus and intuitionistic proofs share the equational theory of cartesian closed categories, a link sometimes called the Curry–Howard–Lambek correspondence. [Eugenio Moggi](#moggi-1989) used monads to structure the semantics of programming languages ([1989](#moggi-1989), [1991](#moggi-1991)), Philip Wadler carried them into functional programs, and Haskell has used them for input and output since 1996; its [library](#haskell-base) calls the monad "a concept from a branch of mathematics known as category theory", adding that a programmer had best "think of a monad as an abstract datatype of actions".

**Probability and statistics.** Random processes as arrows, Markov categories, and entropy characterised from the arrows: see [probability and entropy](/positioning/subjects/c/ct/probability-and-entropy/).

**Physics.** [Michael Atiyah](#atiyah-1988) axiomatised topological quantum field theories in 1988 on the model of homology theories, which he describes as functors; [John Baez](#baez-1995) and [James Dolan](#baez-1995) proposed (1995) to describe extended theories as higher functors out of a free higher category, the cobordism hypothesis, which would classify them. [Samson Abramsky](#abramsky-2004) and [Bob Coecke](#abramsky-2004) recast quantum mechanics in 2004 in terms of "compact closed categories with biproducts", which led to the ZX-calculus for qubits (Coecke and Ross Duncan) and the diagrammatic textbook [*Picturing Quantum Processes*](#coecke-2017) ([Coecke](#coecke-2017) and [Aleks Kissinger](#coecke-2017), 2017).

**Machine learning.** Backpropagation has been described as a functor ([Brendan Fong](#fong-2019a), [David Spivak](#fong-2019a) and [Tuyéras](#fong-2019a), 2019) and gradient-based learning in terms of lenses and parametrised maps ([2021](#cruttwell-2021)); a [2024 position paper](#gavranovic-2024) proposes monads valued in a 2-category of parametric maps as one theory of network architectures. In interpretability, one proposal draws models as string diagrams ("compositional interpretability", [Tull](#tull-2024), [Coecke](#tull-2024) and others, 2024).

**Language.** Grammar as a calculus of types, meaning composed along a grammar, and structure from text statistics: see [category theory of language](/positioning/subjects/c/ct/category-theory-of-language/).

**Applied category theory.** The field describes itself as efforts "to transport the ideas of category theory from mathematics to other disciplines in science, engineering, and industry". It has an annual conference (since Leiden, 2018), the journal *Compositionality* (from 2019), the Topos Institute (founded by Fong and Spivak in Berkeley, 2019), and [Fong](#fong-2019b) and [Spivak](#fong-2019b)'s textbook [*An Invitation to Applied Category Theory: Seven Sketches in Compositionality*](#fong-2019b) (2019), which pairs databases, co-design and electric circuits with categorical structures such as [enrichment](/positioning/subjects/c/ct/enriched-category-theory/) and toposes. Its models include epidemiological stock-and-flow models and biochemical reaction networks.

**Philosophy.** The *Stanford Encyclopedia of Philosophy* [entry](#marquis-2019), by [Jean-Pierre Marquis](#marquis-2019), opens on what category theory is: "At minimum, it is a powerful language, or conceptual framework". For about fifteen years after [Eilenberg and Mac Lane's 1945 paper](#eilenberg-1945), it recounts, the theory was "a convenient language"; it "became more than a convenient language" with [Grothendieck](#grothendieck-1957)'s abelian categories (1957) and the spread of adjoint functors after [Kan](#kan-1958) (1958). The entry asks whether category theory is an alternative to set theory as a foundation, "or whether it is foundational in a different sense altogether"; it judges the autonomy of categorical foundations no longer questioned and their philosophical justification the open issue. Whether category theory gives a framework for mathematical structuralism is disputed between [Geoffrey Hellman](#hellman-2003) (2003), who objected that purely structural objects cannot be located, and [Steve Awodey](#awodey-2004) and [Colin McLarty](#mclarty-2004), who replied in 2004.

## References

- <span id="abramsky-2004"></span>**[Abramsky, Samson](https://en.wikipedia.org/wiki/Samson_Abramsky)** and [Bob Coecke](https://en.wikipedia.org/wiki/Bob_Coecke) (2004). [A categorical semantics of quantum protocols](https://doi.org/10.1109/LICS.2004.1319636). In *Proceedings of the 19th Annual IEEE Symposium on Logic in Computer Science*, 415–425.
- <span id="atiyah-1988"></span>**[Atiyah, Michael](https://en.wikipedia.org/wiki/Michael_Atiyah)** (1988). [Topological quantum field theory](https://doi.org/10.1007/BF02698547). *Publications Mathématiques de l'IHÉS* 68: 175–186.
- <span id="awodey-2004"></span>**[Awodey, Steve](https://en.wikipedia.org/wiki/Steve_Awodey)** (2004). [An answer to Hellman's question: "Does category theory provide a framework for mathematical structuralism?"](https://doi.org/10.1093/philmat/12.1.54). *Philosophia Mathematica* 12(1): 54–64.
- <span id="baez-1995"></span>**[Baez, John C.](https://en.wikipedia.org/wiki/John_C._Baez)** and James Dolan (1995). [Higher-dimensional algebra and topological quantum field theory](https://doi.org/10.1063/1.531236). *Journal of Mathematical Physics* 36(11): 6073–6105.
- <span id="coecke-2017"></span>**[Coecke, Bob](https://en.wikipedia.org/wiki/Bob_Coecke)** and Aleks Kissinger (2017). [*Picturing Quantum Processes*](https://doi.org/10.1017/9781316219317). Cambridge: Cambridge University Press.
- <span id="haskell-base"></span>**Core Libraries Committee** (n.d.). [Control.Monad](https://hackage-content.haskell.org/package/base-4.22.1.0/docs/Control-Monad.html). Haskell `base` library documentation.
- <span id="cruttwell-2021"></span>**Cruttwell, G. S. H.**, Bruno Gavranović, [Neil Ghani](https://en.wikipedia.org/wiki/Neil_Ghani), Paul Wilson and Fabio Zanasi (2022). [Categorical foundations of gradient-based learning](https://doi.org/10.1007/978-3-030-99336-8_1). In *Programming Languages and Systems* (ESOP 2022), Lecture Notes in Computer Science, 1–28. Cham: Springer. Open copy: [arXiv:2103.01931](https://arxiv.org/abs/2103.01931) (2021).
- <span id="eilenberg-1945"></span>**[Eilenberg, Samuel](/positioning/persons/e/eilenberg/)** and [Saunders Mac Lane](/positioning/persons/m/mac-lane/) (1945). [General theory of natural equivalences](https://doi.org/10.1090/S0002-9947-1945-0013131-6). *Transactions of the American Mathematical Society* 58: 231–294.
- <span id="fong-2019a"></span>**Fong, Brendan**, [David Spivak](https://en.wikipedia.org/wiki/David_Spivak) and Rémy Tuyéras (2019). [Backprop as functor: a compositional perspective on supervised learning](https://doi.org/10.1109/LICS.2019.8785665). In *2019 34th Annual ACM/IEEE Symposium on Logic in Computer Science (LICS)*, 1–13.
- <span id="fong-2019b"></span>**Fong, Brendan** and [David I. Spivak](https://en.wikipedia.org/wiki/David_Spivak) (2019). [*An Invitation to Applied Category Theory: Seven Sketches in Compositionality*](https://doi.org/10.1017/9781108668804). Cambridge: Cambridge University Press.
- <span id="gavranovic-2024"></span>**Gavranović, Bruno**, Paul Lessard, Andrew Dudzik, Tamara von Glehn, João G. M. Araújo and Petar Veličković (2024). [Position: categorical deep learning is an algebraic theory of all architectures](https://proceedings.mlr.press/v235/gavranovic24a.html). In *Proceedings of the 41st International Conference on Machine Learning* (PMLR 235), 15209–15241. Open copy: [arXiv:2402.15332](https://arxiv.org/abs/2402.15332).
- <span id="grothendieck-1957"></span>**[Grothendieck, Alexander](/positioning/persons/g/grothendieck/)** (1957). [Sur quelques points d'algèbre homologique](https://doi.org/10.2748/tmj/1178244839). *Tôhoku Mathematical Journal* 9(2): 119–221.
- <span id="hellman-2003"></span>**[Hellman, Geoffrey](https://en.wikipedia.org/wiki/Geoffrey_Hellman)** (2003). [Does category theory provide a framework for mathematical structuralism?](https://doi.org/10.1093/philmat/11.2.129) *Philosophia Mathematica* 11(2): 129–157.
- <span id="kan-1958"></span>**[Kan, Daniel M.](https://en.wikipedia.org/wiki/Daniel_Kan)** (1958). [Adjoint functors](https://doi.org/10.1090/S0002-9947-1958-0131451-0). *Transactions of the American Mathematical Society* 87(2): 294–329.
- <span id="lambek-1980"></span>**[Lambek, Joachim](/positioning/persons/l/lambek/)** (1980). From λ-calculus to cartesian closed categories. In J. Seldin and J. Hindley (eds), *To H. B. Curry: Essays on Combinatory Logic, λ-calculus and Formalism*, 375–402. London: Academic Press.
- <span id="lambek-1986"></span>**[Lambek, Joachim](/positioning/persons/l/lambek/)** and P. J. Scott (1986). [*Introduction to Higher Order Categorical Logic*](https://archive.org/details/introductiontohi0000lamb) (Cambridge Studies in Advanced Mathematics 7). Cambridge: Cambridge University Press.
- <span id="lawvere-1964"></span>**[Lawvere, F. William](/positioning/persons/l/lawvere/)** (1964). [An elementary theory of the category of sets](https://doi.org/10.1073/pnas.52.6.1506). *Proceedings of the National Academy of Sciences* 52(6): 1506–1511. [Open reprint](http://www.tac.mta.ca/tac/reprints/articles/11/tr11.pdf) of the long version: *Reprints in Theory and Applications of Categories* 11 (2005).
- <span id="marquis-2019"></span>**Marquis, Jean-Pierre** (2019). [Category theory](https://plato.stanford.edu/entries/category-theory/). *Stanford Encyclopedia of Philosophy* (first published 6 December 1996; substantive revision 29 August 2019).
- <span id="mclarty-2004"></span>**[McLarty, Colin](https://en.wikipedia.org/wiki/Colin_McLarty)** (2004). [Exploring categorical structuralism](https://doi.org/10.1093/philmat/12.1.37). *Philosophia Mathematica* 12(1): 37–53.
- <span id="moggi-1989"></span>**[Moggi, Eugenio](https://en.wikipedia.org/wiki/Eugenio_Moggi)** (1989). [Computational lambda-calculus and monads](https://doi.org/10.1109/LICS.1989.39155). In *Proceedings of the Fourth Annual Symposium on Logic in Computer Science*, 14–23.
- <span id="moggi-1991"></span>**[Moggi, Eugenio](https://en.wikipedia.org/wiki/Eugenio_Moggi)** (1991). [Notions of computation and monads](https://doi.org/10.1016/0890-5401%2891%2990052-4). *Information and Computation* 93(1): 55–92.
- <span id="tull-2024"></span>**Tull, Sean**, Robin Lorenz, Stephen Clark, Ilyas Khan and [Bob Coecke](https://en.wikipedia.org/wiki/Bob_Coecke) (2024). [Towards compositional interpretability for XAI](https://arxiv.org/abs/2406.17583). Preprint, arXiv:2406.17583.
