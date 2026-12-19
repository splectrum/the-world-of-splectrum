---
layout: default
lastmod: 2026-12-19
title: "Yiannis Vlassopoulos"
description: "Yiannis Vlassopoulos: noncommutative geometry with Kontsevich, tensor-network language models, text as an enriched category, tropical geometry of texts."
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Vlassopoulos

# Yiannis Vlassopoulos

[Yiannis Vlassopoulos](https://www.ilsp.gr/en/members/yannis-vlassopoulos-en/), a mathematician who has worked both in algebraic geometry and on the mathematics of language models, took a degree in mathematics at the University of Athens in 1992 and a PhD at Duke University in 1998 under David Morrison, with the dissertation "Quantum Cohomology and the Loop Space", on algebraic geometry related to string theory and mirror symmetry. In 2002 he went to the IHÉS at Bures-sur-Yvette on a Marie Curie fellowship with [Maxim Kontsevich](https://en.wikipedia.org/wiki/Maxim_Kontsevich), and afterwards worked there as a researcher, for an extended period until 2019, on noncommutative derived algebraic geometry and topological quantum field theories. Since 2015 he has focused on modelling natural language, first with tensor networks; his papers of 2020–21 give his affiliation as Tunnel, a company in New York. The Institute for Language and Speech Processing of the Athena Research Center in Athens lists him as an adjunct researcher, and his papers of 2024–26 give the Athena Research Center and the IHÉS. He has co-organised the IHÉS's annual conference "Mathematics for and by Large Language Models" since 2024, at first with François Charton and Michael Douglas.

---

## Geometry and language

**Geometry.** In a paper of 2002 he formulated a conjecture, following Givental, for computing the quantum cohomology D-module of a symplectic manifold from Morse-theoretic data on its loop space, and proved it for a class of toric manifolds. With Kontsevich, and later with Alex Takeda, he introduced pre-Calabi–Yau algebras, "a notion generalizing Calabi-Yau structures on A-infinity algebras and categories", a noncommutative analogue of a Poisson structure ("Pre-Calabi-Yau algebras and topological quantum field theories", *European Journal of Mathematics*, 2025).

**Language as a tensor network.** With Vasily Pestun, in "Tensor network language model" (arXiv 2017), he proposed a statistical model for "systems with long distance correlations such as natural languages", built from tensor networks of the kind used in renormalisation-group computations. With Pestun and [John Terilla](/positioning/persons/t/terilla/), in "Language as a matrix product state" (arXiv 2017), he modelled language as a matrix product state, a model given on [Category Theory of Language](/positioning/subjects/c/ct/category-theory-of-language/#the-enriched-category-of-texts).

**Text as an enriched category.** With [Tai-Danae Bradley](/positioning/persons/b/bradley-td/), in "Language Modeling with Reduced Densities" (arXiv 2020; *Compositionality*, 2021), he showed "that sequences of symbols from a finite alphabet, such as those found in a corpus of text, form a category enriched over probabilities", naming the tensor network models as a "source of inspiration". With Bradley and Terilla, in "An Enriched Category Theory of Language: From Syntax to Semantics" (arXiv 2021; *La Matematica*, 2022), he made it a category whose arrows carry the probability that one text extends another, each text's profile of possible extensions being what the authors take as its meaning, told on [Category Theory of Language](/positioning/subjects/c/ct/category-theory-of-language/#the-enriched-category-of-texts). An algebraic picture of language runs through both papers; in the words of the paper with Bradley and Terilla, translating between languages "involves a change of coordinates on the space of meanings", a picture it calls "inspirational, but incomplete".

**Directed metrics and tropical geometry.** In "Directed Metric Structures arising in Large Language Models" (arXiv 2024), he and Stéphane Gaubert present the work as "continuing the approach introduced in" the paper with Bradley and Terilla, and change "the view point from probabilities to -log probabilities", a step that paper already takes: the probabilities of text extensions give a directed distance between texts. The texts embed isometrically, by what the authors call the Yoneda embedding, as generators of extremal rays of a polyhedron, their "(min,+) (tropical) linear span", which "has generally exponentially many additional extremal rays – that are not in the image of" the texts and "can be considered as a space parameterizing semantics". The polyhedron is compatible with adding text, which gives "a Boltzmann weighted linear combination of the vectors for words in that text", which the authors call "similar to the one calculated by transformer neural networks in the self attention module". The polyhedron is "the lattice closure of (a version of) the so called, Isbell completion", for which, in the case of such distances, they credit Simon Willerton. "All constructions have interpretations in category theory but we don't use category theory explicitly." In an appendix they place syntax and semantics in "a very basic duality in mathematics", between algebra and geometry, and since "we can translate between languages", the categories of presheaves of different languages "should be equivalent. This is a well known notion called Morita equivalence", with Hochschild homology as a candidate for "semantic invariants": "a future direction of research".

**Neural networks as games.** In a further paper with Gaubert (arXiv 2025), "the output of a ReLU neural network can be interpreted as the value of a zero-sum, turn-based, stopping game", evaluating the network "is the same as running the Shapley-Bellman backward recursion", and training becomes "an inverse game problem".

---

## Key works

- "Quantum Cohomology and the Loop Space" (PhD dissertation, Duke University, 1998)
- "Tensor network language model", with Vasily Pestun (2017; [arXiv](https://arxiv.org/abs/1710.10248))
- "Language as a matrix product state", with Vasily Pestun and John Terilla (2017; [arXiv](https://arxiv.org/abs/1711.01416))
- "Language Modeling with Reduced Densities", with Tai-Danae Bradley (*Compositionality*, 2021; [arXiv](https://arxiv.org/abs/2007.03834))
- "An Enriched Category Theory of Language: From Syntax to Semantics", with Tai-Danae Bradley and John Terilla (*La Matematica*, 2022; [arXiv](https://arxiv.org/abs/2106.07890))
- "Directed Metric Structures arising in Large Language Models", with Stéphane Gaubert (2024; [arXiv](https://arxiv.org/abs/2405.12264))
- "Pre-Calabi-Yau algebras and topological quantum field theories", with Maxim Kontsevich and Alex Takeda (*European Journal of Mathematics*, 2025; [arXiv](https://arxiv.org/abs/2112.14667))
- "Relu and softplus neural nets as zero-sum turn-based games", with Stéphane Gaubert (2025; [arXiv](https://arxiv.org/abs/2512.20582))
