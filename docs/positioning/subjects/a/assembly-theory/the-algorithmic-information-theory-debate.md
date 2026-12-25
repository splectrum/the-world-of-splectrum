---
layout: default
lastmod: 2026-12-25
title: "Assembly Theory — The Algorithmic Information Theory Debate"
description: "Is the assembly index new, or a form of compression? The objection of Zenil and colleagues from algorithmic information theory, and the authors' reply."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Assembly Theory](/positioning/subjects/a/assembly-theory/) > The Algorithmic Information Theory Debate

# The Algorithmic Information Theory Debate

Is the [assembly index](/positioning/subjects/a/assembly-theory/the-conceptual-move/), the fewest joining steps that build an object, a new measure? Its critics say that it restates what *algorithmic information theory* already has. There the *algorithmic* or [Kolmogorov](/positioning/persons/k/kolmogorov/) complexity of an object is the length of the shortest program that produces it. It cannot be computed in general and can only be estimated. A common estimate is how small a file becomes under a compression program, such as those of the *Lempel–Ziv* family, which mainly find what repeats. *Shannon entropy* measures how evenly the symbols of a message are spread.

---

## The objection

[Hector Zenil](/positioning/persons/z/zenil/) and his colleagues have pressed the objection in several papers since 2022. They argue that the assembly index is equivalent to compression of the Lempel–Ziv kind and so to Shannon entropy, and that it is therefore "an approximation to algorithmic complexity" which explains neither selection nor evolution ([Abrahão and others](#abrahao-2024), 2024). They report that other well-known measures separate the molecules in the assembly theorists' own data equally well ([Uthamacumaran and others](#uthamacumaran-2024), 2024).

---

## The replies

Cole Mathis, who has worked on the theory, answered the first version of the paper by Uthamacumaran and others, a preprint of 2022 which likened the index to another method of compression, *Huffman coding*: the aim "is not to find an optimal compression of molecules, but to bound the number of unit operations required to construct a molecule" ([Mathis](#mathis-2022), 2022). Describing a thing, on this reply, is not the same as making it.

A fuller reply came from [Christopher Kempes and others](#kempes-2025) (2025), Walker and Cronin among them.

**Not the same measure.** There are strings, they argue, with the same entropy and different assembly indices, and computing the index of a string is, in the technical sense *NP-complete*, a far harder problem than running a compression program of the Lempel–Ziv kind.

**About building.** The index is defined through joining operations that can be carried out physically, they say, and is meant to capture how an object can be made, not how briefly it can be written down.

**Measurable.** The index of a molecule, they say, can be estimated in the laboratory, as told under [the biosignature claim](/positioning/subjects/a/assembly-theory/the-biosignature-claim/). Algorithmic complexity, on their account, cannot be measured in this way.

---

## The answer of 2026

[Luan Ozelim and others](#ozelim-2026) (2026), Zenil among them, replied that the strings offered as a counterexample are too special: on longer and more varied ones the index follows compression and entropy, and being hard to compute gives a measure no more power to explain. The dispute goes on. Other views of whether the measure is new are given under [other reception](/positioning/subjects/a/assembly-theory/other-reception/).

## References

- <span id="abrahao-2024"></span>**Abrahão, Felipe S.**, Santiago Hernández-Orozco, Narsis A. Kiani, Jesper Tegnér and [Hector Zenil](/positioning/persons/z/zenil/) (2024). [Assembly Theory is an approximation to algorithmic complexity based on LZ compression that does not explain selection or evolution](https://doi.org/10.1371/journal.pcsy.0000014). *PLOS Complex Systems* 1(1): e0000014.
- <span id="kempes-2025"></span>**Kempes, Christopher P.**, Michael Lachmann, Andrew Iannaccone, G. Matthew Fricke, M. Redwan Chowdhury, [Sara I. Walker](/positioning/persons/w/walker/) and [Leroy Cronin](/positioning/persons/c/cronin/) (2025). [Assembly theory and its relationship with computational complexity](https://doi.org/10.1038/s44260-025-00049-9). *npj Complexity* 2: 27.
- <span id="mathis-2022"></span>**Mathis, Cole** (2022). [On the salient misunderstandings of assembly theory](https://colemathis.github.io/blog/2022-10-25-SalientMisunderstandings). Blog post, 25 October 2022.
- <span id="ozelim-2026"></span>**Ozelim, Luan**, Abicumaran Uthamacumaran, Felipe S. Abrahão, Santiago Hernández-Orozco, Narsis A. Kiani, Jesper Tegnér, Francisco Hernández-Quiroz and [Hector Zenil](/positioning/persons/z/zenil/) (2026). [Assembly theory collapses to dictionary compression and is rendered redundant by common statistical algorithms](https://doi.org/10.1038/s44260-026-00088-w). *npj Complexity* 3: 37.
- <span id="uthamacumaran-2024"></span>**Uthamacumaran, Abicumaran**, Felipe S. Abrahão, Narsis A. Kiani and [Hector Zenil](/positioning/persons/z/zenil/) (2024). [On the salient limitations of the methods of assembly theory and their classification of molecular biosignatures](https://doi.org/10.1038/s41540-024-00403-y). *npj Systems Biology and Applications* 10: 82.
