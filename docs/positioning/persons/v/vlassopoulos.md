---
layout: default
lastmod: 2026-12-24
title: "Yiannis Vlassopoulos"
description: "Yiannis Vlassopoulos, mathematician: tensor networks for language, texts as an enriched category and a geometry of meanings."
summary: 'Yiannis Vlassopoulos is a mathematician who has worked on noncommutative geometry and, since 2015, on the mathematics of language. With others he proposed to treat texts as an *enriched category*, weighted by the probability that one text grows into another, and to look for a text''s meaning in its extensions. From the probabilities they draw distances, and from those a many-sided body they see as a space of meanings.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Vlassopoulos

# Yiannis Vlassopoulos

{% include person-summary.html %}

[Vlassopoulos](https://www.ilsp.gr/en/members/yannis-vlassopoulos-en/) took a degree in mathematics in Athens and a doctorate at Duke University in 1998. In 2002 he went to the Institut des Hautes Études Scientifiques near Paris, at first working with Maxim Kontsevich, and worked there for a long period, until 2019. He has worked on natural language since 2015 and is now at the Athena Research Center in Athens.

---

## Geometry

**Pre-Calabi–Yau algebras** are a notion he developed with Kontsevich and later Alex Takeda in *noncommutative geometry*, which treats algebras, in which *ab* and *ba* may differ, as if they were spaces. They are the counterpart there of the *Poisson structure*, which mechanics needs in ordinary geometry ([2025](#kontsevich-2025)).

---

## Language

**Tensor networks.** In a text, words far apart depend on one another. A *tensor network* builds one huge table of numbers out of many small linked ones, as physicists do for many particles that depend on one another. With Vasily Pestun he proposed such a model of language ([2017a](#pestun-2017a)), and with Pestun and [Terilla](/positioning/persons/t/terilla/) studied the form that is a chain, the *matrix product state* ([2017b](#pestun-2017b)).

**Texts as an enriched category.** A *category* is a collection of things with arrows between them; it is [*enriched*](/positioning/subjects/c/ct/enriched-category-theory/) when each arrow carries a value. Here the things are texts: an arrow leads from a text to every text that contains it, and carries the probability of that extension. A text's meaning is, they propose, the whole of its extensions with their probabilities ([with Tai-Danae Bradley](#bradley-2021), 2021; [with Bradley and Terilla](#bradley-2022)).

**Distances.** Take minus the logarithm of a probability: a likely continuation is then near, an unlikely one far. The distance has a direction: there is a way from "red" to "red firetruck", and none back ([Bradley and others](#bradley-2022)). Such a distance is a *directed metric* ([with Stéphane Gaubert](#gaubert-2024), 2024).

**The space of meanings.** From these distances he and Gaubert build a many-dimensional body with flat sides, a *polyhedron*. Each text lies on one of its edges, at the right distances from the others. The body has in general many more edges than there are texts, and can, they suggest, be seen as a space of meanings. A text is approximated by a weighted sum of its words, and this they compare to the *attention* step of a language model. The geometry is called *tropical*: it rests on an arithmetic in which one takes the smaller of two numbers instead of adding, and adds instead of multiplying ([2024](#gaubert-2024)).

**Comparing languages.** Since one can translate, the spaces of meaning of two languages should, they expect, be equivalent in a sense that algebra makes precise (*Morita equivalence*). This is a plan, not yet a result ([2024](#gaubert-2024)).

---

## Networks

**Neural networks as games.** The output of a common kind of neural network is, they show, the value of a game in which one player wins what the other loses, and training is finding the game from its values ([with Gaubert](#gaubert-2025), 2025).

---

## References

- <span id="bradley-2021"></span>**[Bradley, Tai-Danae](/positioning/persons/b/bradley-td/)** and Yiannis Vlassopoulos (2021). [Language modeling with reduced densities](https://doi.org/10.32408/compositionality-3-4). *Compositionality* 3: 4.
- <span id="bradley-2022"></span>**[Bradley, Tai-Danae](/positioning/persons/b/bradley-td/)**, [John Terilla](/positioning/persons/t/terilla/) and Yiannis Vlassopoulos (2022). [An enriched category theory of language: from syntax to semantics](https://doi.org/10.1007/s44007-022-00021-2). *La Matematica* 1(2): 551–580. Open copy: [arXiv:2106.07890](https://arxiv.org/abs/2106.07890) (2021).
- <span id="gaubert-2024"></span>**Gaubert, Stéphane** and Yiannis Vlassopoulos (2024). [Directed metric structures arising in large language models](https://arxiv.org/abs/2405.12264). Preprint, arXiv:2405.12264.
- <span id="gaubert-2025"></span>**Gaubert, Stéphane** and Yiannis Vlassopoulos (2025). [Relu and softplus neural nets as zero-sum turn-based games](https://arxiv.org/abs/2512.20582). Preprint, arXiv:2512.20582.
- <span id="kontsevich-2025"></span>**[Kontsevich, Maxim](https://en.wikipedia.org/wiki/Maxim_Kontsevich)**, Alex Takeda and Yiannis Vlassopoulos (2025). [Pre-Calabi–Yau algebras and topological quantum field theories](https://doi.org/10.1007/s40879-024-00802-9). *European Journal of Mathematics* 11(1).
- <span id="pestun-2017a"></span>**Pestun, Vasily** and Yiannis Vlassopoulos (2017a). [Tensor network language model](https://arxiv.org/abs/1710.10248). Preprint, arXiv:1710.10248.
- <span id="pestun-2017b"></span>**Pestun, Vasily**, [John Terilla](/positioning/persons/t/terilla/) and Yiannis Vlassopoulos (2017b). [Language as a matrix product state](https://arxiv.org/abs/1711.01416). Preprint, arXiv:1711.01416.

---

See also: [Category theory of language](/positioning/subjects/c/ct/category-theory-of-language/)
