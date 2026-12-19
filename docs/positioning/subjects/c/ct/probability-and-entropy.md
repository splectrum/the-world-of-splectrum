---
layout: default
lastmod: 2026-12-19
title: "Probability and Entropy"
description: "Category theory applied to probability and information: random processes as arrows, Markov categories, entropy from the arrows, magnitude and diversity."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Category Theory](/positioning/subjects/c/ct/) > Probability and Entropy

# Probability and Entropy

Category theory has been applied to probability, statistics and information along several lines. Random processes become the arrows of a category; the rules of conditional probability and of statistics become properties of those arrows; and Shannon entropy is characterised as the only measure of information loss that behaves well along them. A separate line, magnitude, starts from the size of a category and meets measures of diversity and entropy.

## Random processes as arrows

[F. William Lawvere](/positioning/persons/l/lawvere/)'s "The Category of Probabilistic Mappings" (written in 1962, long unpublished, published in 2025) takes as arrows the probabilistic mappings: a mapping that "assigns, to each point in Ω, a probability measure on Ω′". Ordinary functions sit inside, sending each point to a single point: "Probabilistic mappings of this special sort we call deterministic." Composing such arrows chains conditional probabilities. Giry's "A categorical approach to probability theory" (1982) made the structure explicit as what is now called the Giry monad, which sends a space to the space of probability distributions on it; the Markov kernels, the arrows it gives rise to, form a category. Lawvere later described his own construction in the same terms: an adjointness between deterministic and probabilistic mappings, "hence there is, by composition, a monad". Čencov considered the same category, as statistical decision rules, from 1965, in Tobias Fritz's words "apparently independently".

## Markov categories

Cho and Jacobs, "Disintegration and Bayesian inversion via string diagrams" (2019), started from "joint = conditional · marginal" and defined conditioning and Bayesian inversion abstractly, with string diagrams, in categories of processes that can copy and discard values. Fritz named these Markov categories ("A synthetic approach to Markov kernels, conditional independence and theorems on sufficient statistics", 2020) and used them to prove conditioning, conditional independence and the classical theorems on sufficient statistics (Fisher–Neyman, Basu, Bahadur) once, for discrete, measure-theoretic and Gaussian probability alike. He adds his own caution: "we certainly cannot claim that our formalism in its present form is as solid or as definite as the theory of abelian categories", though it "has the potential to become a new paradigm for the mathematical foundations of probability and statistics". De Finetti's theorem on exchangeable sequences has since been proved in the same language (Fritz, Gonda and Perrone, 2021).

## Entropy from the arrows

John Baez, Fritz and Tom Leinster, "A characterization of entropy in terms of information loss" (2011), look not at the entropy of a distribution but at the change of entropy along a measure-preserving map between finite probability spaces: since such a map can merge points but not split them, entropy can only fall, and the fall is the information lost. Their result: "Shannon entropy gives the only concept of information loss that is functorial, convex-linear and continuous", up to a constant multiple. Functorial means that "the amount of information lost in the whole process is the sum of the amounts lost at each stage". In their words: "The charm of this result is that the first two hypotheses look like linear conditions, and none of the hypotheses hint at any special role for the function −p ln p, but it emerges in the conclusion." They build on Faddeev (1956) and Furuichi; bending one condition gives "the so-called Tsallis entropy of order α". Baez and Fritz (2014) characterised relative entropy in the same way: up to a scalar multiple, the only such measure of what a measurement with a hypothesis teaches. Leinster's *Entropy and Diversity* (2021) gives a general categorical construction which, "when given as input the real line and the notion of finite probability distribution, automatically produces as output the notion of Shannon entropy".

## Magnitude and diversity

Leinster's magnitude starts elsewhere, from size. He defined the Euler characteristic of a category (2008) and, renaming it magnitude, extended it to enriched categories and so to metric spaces ("The magnitude of metric spaces", 2013): "Many mathematical objects carry a canonical notion of size. Sets have cardinality, vector spaces have dimension, topological spaces have Euler characteristic, and probability spaces have entropy. This work adds a new item to the list: metric spaces have magnitude." The magnitude of a finite metric space can be thought of as its "effective number of points"; a line segment of length t has magnitude 1 + t/2. It had already appeared in ecology: "In 1994, Solow and Polasky ... isolated a particular quantity that they called the 'effective number of species'. It is the same as our magnitude."

The link to entropy runs through diversity. The Hill numbers, the ecologists' diversity measures of 1973, are, in Leinster's words, "the result of taking either the Rényi entropies H<sub>q</sub> or the q-logarithmic entropies S<sub>q</sub> and converting them into effective numbers"; the q-logarithmic entropies are better known as Tsallis entropies, and Leinster notes they "seem to have first appeared" in a 1967 paper by Havrda and Charvát. *Entropy and Diversity* proves that, among measures based on abundances alone, the Hill numbers are "the only measures of diversity satisfying certain logically fundamental properties", and extends them to measures that take the similarity between species into account; the maximum of these is, in important families of cases, the magnitude of the space. Leinster adds a caution: a biological measure "must be justifiable in purely biological terms, rather than by borrowing authority from information theory, category theory, or any other field".

[Tai-Danae Bradley](/positioning/persons/b/bradley-td/) and Juan Pablo Vigneaux (2025) build a category of texts from a language model's probabilities, compute the magnitude of an associated generalized metric space, and find a sum of Tsallis entropies plus a count of the possible outputs; see [category theory of language](/positioning/subjects/c/ct/category-theory-of-language/).

## Further lines

- **Information geometry.** Čencov showed the Fisher information metric to be the unique metric, up to a factor, invariant under Markov morphisms; Amari named the field in 1985.
- **Information cohomology.** Baudot and Bennequin (2015) treat entropy as "the first homological invariant of a structure of information"; in Vigneaux's extension, the "only 1-cocycles are Shannon entropy or Tsallis α-entropy, depending on the value of the parameter" (2020).
- **Divergences on the arrows.** Perrone (2024) captures information-theoretic quantities in "an enriched version of Markov categories, where the spaces of morphisms are equipped with a divergence or even a metric", joining this branch to [enriched category theory](/positioning/subjects/c/ct/enriched-category-theory/).
- **Bayesian inference.** Culbertson and Sturtz (2014) give a categorical foundation for Bayesian inference; Smithe's Bayesian lenses compose Bayesian inversions, part of a compositional account of active inference.
- **Probabilistic programming.** Quasi-Borel spaces (Heunen, Kammar, Staton and Yang, 2017) replace measurable spaces where higher-order probabilistic programs need it.

For entropy itself, across physics and information theory, see the [entropy](/positioning/subjects/e/entropy/) subject.

## Key works

- Lawvere, F. W., "The Category of Probabilistic Mappings, With Applications to Stochastic Processes, Statistics, and Pattern Recognition" (1962; Lawvere Archive, 2025) — random processes as arrows
- Giry, M., "A Categorical Approach to Probability Theory," *Lecture Notes in Mathematics* 915 (Springer, 1982) — the Giry monad
- Fritz, T., "A Synthetic Approach to Markov Kernels, Conditional Independence and Theorems on Sufficient Statistics," *Advances in Mathematics* 370 (2020) — Markov categories
- Baez, J., Fritz, T., and Leinster, T., "A Characterization of Entropy in Terms of Information Loss," *Entropy* 13 (2011) — Shannon entropy from information loss
- Leinster, T., "The Magnitude of Metric Spaces," *Documenta Mathematica* 18 (2013) — magnitude
- Leinster, T., *Entropy and Diversity: The Axiomatic Approach* (Cambridge, 2021) — Hill numbers, diversity and entropy
