---
layout: default
lastmod: 2026-12-31
title: "Assembly Theory, Compression and Selection"
description: "How the assembly index stands to compression and other measures of complexity, and what the word selection explains in assembly theory."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Assembly Theory](/positioning/subjects/a/assembly-theory/) > Assembly Theory, Compression and Selection

# Assembly Theory, Compression and Selection

A thing is complex if it takes many steps to make. It is also complex if it takes many words to describe. *Assembly theory* counts the steps: its [assembly index](/positioning/subjects/a/assembly-theory/the-theory/) is the fewest joining steps that build an object, when parts may be used again. Older measures of complexity count the length of the description. Do the two come to the same? And if a high index in many copies shows that something was selected, what has been explained?

---

## Making and describing

**Algorithmic complexity**, also called *Kolmogorov complexity* after [Andrey Kolmogorov](/positioning/persons/k/kolmogorov/), is the length of the shortest program that produces an object. It cannot be computed in general and can only be estimated. A common estimate is how small a file becomes under a compression program, such as those of the *Lempel–Ziv* family, which mainly find what repeats. *Shannon entropy*, a third measure, says how evenly the symbols of a message are spread.

**The index as compression.** Using a part again saves a step in building, and naming a passage again saves space in a file. The assembly index is therefore equivalent to compression of the Lempel–Ziv kind, argue [Hector Zenil](/positioning/persons/z/zenil/) and his colleagues, and so to Shannon entropy ([Felipe Abrahão and others](#abrahao-2024), 2024). It would then only approximate algorithmic complexity. [Johannes Jaeger](#jaeger-2024) (2024) too sees in it a special case of older measures.

**The index as a count of operations.** The authors of the theory answer that the two have different aims. The index is not meant to find the shortest description of a molecule, but the least number of operations that must be carried out to build it ([Cole Mathis](#mathis-2022), 2022). One can describe a molecule briefly without having made it. And the index of a molecule can be estimated in the laboratory, they add, while algorithmic complexity cannot ([Christopher Kempes and others](#kempes-2025), 2025).

**Different values.** Can the two be told apart by their results? There are strings with the same entropy and different indices, Kempes and his co-authors show. Computing the index is also a far harder problem than running a compression program, and belongs to the problems called *NP-complete*. Zenil's group replies that the strings in question are too special: on longer and more varied ones the index follows compression and entropy. That a measure is hard to compute, they add, gives it no more power to explain ([Luan Ozelim and others](#ozelim-2026), 2026).

**Shortest routes in chemistry.** The index can also be placed in another family. [Christoph Flamm, Daniel Merkle and Peter Stadler](#flamm-2025) (2025, a preprint) show that finding it is one case of a known mathematical problem, the search for the shortest way through a network of reactions. Chemists have done something closely related since the 1960s, when they plan a synthesis backwards from its product. Seen so, they conclude, many other measures are just as natural, and some are easier to compute.

---

## Selection

**One account of selection.** Physics, the theory's authors hold, does not say what a thing is good for, and the theory of evolution does not say where new variants come from. Assembly theory is meant to join the two in one account of selection. Something has been selected, on this account, when some of the possible things are made more often than others ([Abhishek Sharma and others](#sharma-2023), 2023). For the cosmologist [George Ellis](#ellis-2023) (2023) this is an attempt to fill a gap: how purpose arises in a world whose basic laws know none.

**The cause of selection.** This sense of the word is thin, objects [Jaeger](#jaeger-2024). It says that there is a bias and how strong it is, but not what brought it about, and that need not have been natural selection. In Austria there are many elaborate hammers for beating schnitzel. With the theory one could infer that they were selected for, but not by what, or in what way. The authors themselves write that they do not model what a thing is good for ([2023](#sharma-2023)). For Jaeger the theory is therefore a tool for noticing that a new level of order acts on what is below it, and not a new foundation for biology.

**Chemical reactivity.** How often a molecule is made also depends on how readily its parts react. Of chemistry the theory knows only how many bonds an atom can have, objects [Steven Benner](#benner-2023) (2023), while in a real reaction much depends on what else the atom is bound to. A count of steps, on this objection, leaves out much of what decides which molecules there are.

---

## References

- <span id="abrahao-2024"></span>**Abrahão, Felipe S.**, Santiago Hernández-Orozco, Narsis A. Kiani, Jesper Tegnér and [Hector Zenil](/positioning/persons/z/zenil/) (2024). [Assembly Theory is an approximation to algorithmic complexity based on LZ compression that does not explain selection or evolution](https://doi.org/10.1371/journal.pcsy.0000014). *PLOS Complex Systems* 1(1): e0000014.
- <span id="benner-2023"></span>**[Benner, Steven A.](https://en.wikipedia.org/wiki/Steven_A._Benner)** (2023). [Assembly theory and agnostic life finding](https://doi.org/10.52400/APJX5069). *Primordial Scoop*, 24 March 2023.
- <span id="ellis-2023"></span>**[Ellis, George F. R.](https://en.wikipedia.org/wiki/George_F._R._Ellis)** (2023). [How purposeless physics underlies purposeful life](https://doi.org/10.1038/d41586-023-03061-y). *Nature* 622(7982): 247–249.
- <span id="flamm-2025"></span>**Flamm, Christoph**, Daniel Merkle and Peter F. Stadler (2025). [Assembly in directed hypergraphs](https://arxiv.org/abs/2505.22826). Preprint, arXiv:2505.22826.
- <span id="jaeger-2024"></span>**Jaeger, Johannes** (2024). [Assembly Theory: What It Does and What It Does Not Do](https://doi.org/10.1007/s00239-024-10163-2). *Journal of Molecular Evolution* 92(2): 87–92.
- <span id="kempes-2025"></span>**Kempes, Christopher P.**, Michael Lachmann, Andrew Iannaccone, G. Matthew Fricke, M. Redwan Chowdhury, [Sara I. Walker](/positioning/persons/w/walker/) and [Leroy Cronin](/positioning/persons/c/cronin/) (2025). [Assembly theory and its relationship with computational complexity](https://doi.org/10.1038/s44260-025-00049-9). *npj Complexity* 2: 27.
- <span id="mathis-2022"></span>**Mathis, Cole** (2022). [On the salient misunderstandings of assembly theory](https://colemathis.github.io/blog/2022-10-25-SalientMisunderstandings). Blog post, 25 October 2022.
- <span id="ozelim-2026"></span>**Ozelim, Luan**, Abicumaran Uthamacumaran, Felipe S. Abrahão, Santiago Hernández-Orozco, Narsis A. Kiani, Jesper Tegnér, Francisco Hernández-Quiroz and [Hector Zenil](/positioning/persons/z/zenil/) (2026). [Assembly theory collapses to dictionary compression and is rendered redundant by common statistical algorithms](https://doi.org/10.1038/s44260-026-00088-w). *npj Complexity* 3: 37.
- <span id="sharma-2023"></span>**Sharma, Abhishek**, Dániel Czégel, Michael Lachmann, Christopher P. Kempes, [Sara I. Walker](/positioning/persons/w/walker/) and [Leroy Cronin](/positioning/persons/c/cronin/) (2023). [Assembly theory explains and quantifies selection and evolution](https://doi.org/10.1038/s41586-023-06600-9). *Nature* 622(7982): 321–328.
