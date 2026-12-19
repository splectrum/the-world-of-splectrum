---
layout: default
lastmod: 2026-12-19
title: "Tai-Danae Bradley"
description: "Tai-Danae Bradley: language as a category of texts enriched over probabilities, formal concepts, magnitude and entropy, and the Math3ma blog."
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Tai-Danae Bradley

# Tai-Danae Bradley

[Tai-Danae Bradley](https://www.math3ma.com/about), a mathematician who applies [category theory](/positioning/subjects/c/ct/) to language and to the text statistics that language models learn from, graduated in mathematics and physics from the City College of New York in 2014. She took her PhD in mathematics at the CUNY Graduate Center in 2020 under [John Terilla](/positioning/persons/t/terilla/), with the dissertation *At the Interface of Algebra and Statistics*. In 2015, while preparing for her qualifying exams, she began the Math3ma blog to explain graduate mathematics accessibly, and from 2017 to 2018 she co-hosted PBS Digital Studios' *Infinite Series*. She held a postdoctoral position at X, the Moonshot Factory, was a research mathematician on Alphabet's Sandbox team in 2021 and, by 2024, at SandboxAQ, a spinout from Alphabet. Since 2021 she has been visiting research professor of mathematics and computer science at The Master's University in Santa Clarita, California, where she co-founded the Math3ma Institute and is its executive director.

---

## Algebra, statistics and language

**Quantum probability for statistics.** Her dissertation "takes inspiration from quantum physics to investigate mathematical structure that lies at the interface of algebra and statistics". A joint probability distribution is modelled as a rank-one density operator; the partial trace gives reduced density operators, whose eigenvectors carry information about how the parts of the system interact, and the dissertation investigates "the extent to which the eigenvectors capture 'concepts'". Its initial inspiration, she writes, "comes from formal concept analysis", and it closes on a construction in which "the 'fixed points' of a morphism with its adjoint encode interesting information"; the 2024 article on nuclei (below) cites the dissertation. With E. Miles Stoudenmire and Terilla she used such states to model sequences ("Modeling Sequences with Quantum States: A Look Under the Hood", 2020), training a tensor network on the extra information the reduced densities carry.

**Language as an enriched category.** With [Yiannis Vlassopoulos](/positioning/persons/v/vlassopoulos/), in "Language Modeling with Reduced Densities" (arXiv 2020; *Compositionality*, 2021), she asked "What mathematical structure exists in unstructured text data?" and answered that sequences of symbols form a category enriched over probabilities. With Terilla and Vlassopoulos, in "An Enriched Category Theory of Language: From Syntax to Semantics" (arXiv 2021; *La Matematica*, 2022), she made this the frame: texts are the objects, the arrow from one text to another carries the probability that the second extends the first, and the resulting category "describes what goes with what". Through the Yoneda embedding each text goes to the profile of its possible extensions, which the authors take as its meaning. Taking minus the logarithm turns the probabilities into distances, which makes the category what, citing [Lawvere](/positioning/persons/l/lawvere/), they call a generalized metric space. She has described the approach as starting from what the data hold rather than proposing a model of language: "we just looked at what LLMs have access to — namely, loads of strings of text — and started identifying some mathematical structure that's there" (Math3ma, 2025). Of the models themselves she said, "I don't know what's actually happening inside transformers. I'm not sure anybody does", and she noted that the claim that meaning can be found in bare syntax is "not an agreed-upon fact" among linguists, who "have debated over whether you need a world model to extract meaning from written language" (*Quanta Magazine*, 2025). The construction and where it stands among theories of meaning are on [Category Theory of Language](/positioning/subjects/c/ct/category-theory-of-language/#the-enriched-category-of-texts).

**Formal concepts from the nucleus.** With [Juan Luis Gastaldi](/positioning/persons/g/gastaldi/) and Terilla she wrote "The Structure of Meaning in Language: Parallel Narratives in Linear Algebra and Category Theory" (*Notices of the AMS*, 2024), which reads the linear algebra of word embeddings through category theory. A table of words against their contexts becomes a profunctor; the fixed points of the round trip it induces, its nuclei, play the part that singular vectors play for a matrix, and with yes-or-no entries they are the formal concepts of formal concept analysis. The authors argue for "a return to a structuralist approach to language"; the argument and the view it answers are on [Category Theory of Language](/positioning/subjects/c/ct/category-theory-of-language/#the-structuralist-claim-and-the-view-it-argues-against).

**Magnitude and entropy.** In "Entropy as a Topological Operad Derivation" (2021) she showed that Shannon entropy defines a derivation of the operad of topological simplices, and that every such derivation is, at a point, a constant multiple of Shannon entropy, building on Faddeev's characterisation of 1956 and Leinster's variation of it. With Juan Pablo Vigneaux, in "The magnitude of categories of texts enriched by language models" (2025), she builds a category of texts from a language model's next-token probabilities and computes the [magnitude](/positioning/subjects/c/ct/probability-and-entropy/#magnitude-and-diversity), Tom Leinster's measure of size, of an associated generalized metric space of texts. The magnitude function is a sum over prompts of Tsallis entropies plus the number of possible outputs, and its derivative recovers a sum of Shannon entropies, "which justifies seeing magnitude as a partition function". "This feels like just the first rung in a very tall ladder," she told *Quanta Magazine* (2025).

---

## Exposition

Besides the Math3ma blog and *Infinite Series*, her exposition includes "What is Applied Category Theory?" (2018), written after the Applied Category Theory workshop of that year, which introduces the field through functorial semantics, compositionality, monoidal categories and decorated cospans, with chemical reaction networks and natural language processing as examples. *Topology: A Categorical Approach* (2020), with Tyler Bryson and Terilla, is a graduate textbook that teaches basic topology in categorical terms.

---

## Key works

- "What is Applied Category Theory?" (2018; [arXiv](https://arxiv.org/abs/1809.05923))
- *At the Interface of Algebra and Statistics* (PhD dissertation, CUNY Graduate Center, 2020; [arXiv](https://arxiv.org/abs/2004.05631))
- *Topology: A Categorical Approach*, with Tyler Bryson and John Terilla (MIT Press, 2020)
- "Modeling Sequences with Quantum States: A Look Under the Hood", with E. Miles Stoudenmire and John Terilla (*Machine Learning: Science and Technology*, 2020; [arXiv](https://arxiv.org/abs/1910.07425))
- "Language Modeling with Reduced Densities", with Yiannis Vlassopoulos (*Compositionality*, 2021; [arXiv](https://arxiv.org/abs/2007.03834))
- "Entropy as a Topological Operad Derivation" (*Entropy*, 2021; [arXiv](https://arxiv.org/abs/2107.09581))
- "An Enriched Category Theory of Language: From Syntax to Semantics", with John Terilla and Yiannis Vlassopoulos (*La Matematica*, 2022; [arXiv](https://arxiv.org/abs/2106.07890))
- "The Structure of Meaning in Language: Parallel Narratives in Linear Algebra and Category Theory", with Juan Luis Gastaldi and John Terilla (*Notices of the AMS*, 2024; [doi](https://doi.org/10.1090/noti2868))
- "The magnitude of categories of texts enriched by language models", with Juan Pablo Vigneaux (*Theory and Applications of Categories*, 2025; [arXiv](https://arxiv.org/abs/2501.06662))
