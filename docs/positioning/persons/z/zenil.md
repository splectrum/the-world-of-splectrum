---
layout: default
lastmod: 2026-12-24
title: "Hector Zenil (1977–)"
description: "Hector Zenil, computer scientist: estimating algorithmic complexity, the coding theorem method, algorithmic information dynamics and assembly theory."
summary: 'Hector Zenil is a computer scientist and complexity researcher who works on measuring how simple or complicated things are. In *algorithmic information theory* the complexity of an object is the length of the shortest program that produces it (*Kolmogorov complexity*). It cannot be computed in general. With Jean-Paul Delahaye and others he developed ways to estimate it for small objects, by running very many small programs and counting what they produce. He uses such estimates to look for causes, by removing parts of a system one at a time. With colleagues he argues that *assembly theory* measures nothing new.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Zenil

# Hector Zenil (1977–)

{% include person-summary.html %}

[Zenil](https://www.kcl.ac.uk/people/hector-zenil) was born in 1977 ([IdRef](https://www.idref.fr/15205149X)). He took a doctorate in computer science at Lille in 2011, with [a thesis](#zenil-2011) under Jean-Paul Delahaye, and a second one in logic and epistemology in Paris. He led a laboratory at the Karolinska Institute in Stockholm, and then did research at Oxford and Cambridge. Since 2024 he has been at King's College London, and co-leads a laboratory that it shares with the Karolinska. In 2013 he also edited a volume on [Stephen Wolfram](/positioning/persons/w/wolfram/)'s *A New Kind of Science*.

---

## Measuring complexity

**Algorithmic complexity**, or *Kolmogorov complexity*, is the length of the shortest program that produces an object. The idea is that of [Andrei Kolmogorov](/positioning/persons/k/kolmogorov/) and others, and the study of it is called *algorithmic information theory*. This length cannot be computed in general, as has been proved, and can only be estimated. The figures of 1234567 and so on, written one after another, look irregular if one counts how often each of them comes. But a very small program can write them.

**The limits of compression** are Zenil's objection to the usual estimate, which measures how small a file becomes under a program that compresses it, such as those of the *Lempel–Ziv* family. Such programs mainly find what repeats, he argues. They therefore come close to *Shannon entropy*, which counts frequencies, and not to algorithmic complexity, and with very short objects they fail.

**The coding theorem method** estimates the complexity of short objects from how often they are produced ([Delahaye and Zenil](#delahaye-2012), 2012; [Fernando Soler-Toscano and others](#soler-toscano-2014), 2014). One runs all small programs, in the form of *Turing machines* up to a certain size, and counts what comes out. What many of them produce is simple, and what hardly any produce is not. That frequent output and low complexity go together is the *coding theorem* of Leonid Levin. It rests on *algorithmic probability*, the chance that a random program produces an object, an idea of [Ray Solomonoff](#solomonoff-1964) (1964).

**The block decomposition method** extends the coding theorem method to larger objects ([2018](#zenil-2018)). One cuts them into small blocks, looks up each block in the table of that method, and adds the values. A block that comes again adds almost nothing.

---

## Applications

**Algorithmic information dynamics** is a way of looking for causes with estimates of algorithmic complexity ([2020b](#zenil-2020b); [a book](#zenil-2023) with Narsis Kiani and Jesper Tegnér, 2023). One removes a part of a system, for example one link of a network, and sees how the estimated complexity changes. If the description of the rest becomes longer, they infer, the link belonged to what produced the network. If it becomes shorter, the link was an extra ([2019](#zenil-2019)). The authors offer this as a complement to the methods of Judea Pearl, or in place of them. Pearl too asks what happens when one intervenes.

**Algorithmically probable mutations** are changes that are the more likely, the shorter the program that brings them about. In most models of evolution all changes are equally likely. In small pictures on the computer the algorithmically probable ones reached a goal faster, if the goal had some order in it ([Santiago Hernández-Orozco, Kiani and Zenil](#hernandez-orozco-2018), 2018). The authors suggest that this may bear on the history of life.

**Randomness made by people** can be measured with the coding theorem method. Of more than 3,400 people who were asked to invent such things as a row of coin tosses, those of about twenty-five did best, and from sixty on the results were clearly worse ([Nicolas Gauvrit, Zenil and others](#gauvrit-2017), 2017).

---

## Assembly theory

**The objection to assembly theory.** [Assembly theory](/positioning/subjects/a/assembly-theory/), the theory of [Leroy Cronin](/positioning/persons/c/cronin/) and [Sara Walker](/positioning/persons/w/walker/), wants to recognise what has come about by selection. For this it counts in how few steps an object can be put together, if parts may be used again (the *assembly index*). Zenil and [his colleagues](#abrahao-2024) (2024) argue that this is equivalent to compression of the Lempel–Ziv kind, and so to Shannon entropy. It would then be only an approximation to algorithmic complexity. On the molecules of the theory's own authors, they report, other well-known measures give much the same results ([Abicumaran Uthamacumaran and others](#uthamacumaran-2024), 2024).

**The reply.** The assembly index is not the same, answer [Christopher Kempes and others](#kempes-2025) (2025). There are objects for which the compression measures give one number and the index gives different ones. Nor was it ever meant, they say, to measure how short a program is. It can be measured on real molecules, and that is what it is for. Zenil's side [replied](#ozelim-2026) in 2026 that the difference disappears in longer and more varied objects. The dispute is told under [the debate with algorithmic information theory](/positioning/subjects/a/assembly-theory/the-algorithmic-information-theory-debate/).

---

## Criticism

**The constant in the coding theorem.** Levin's theorem holds only up to a constant. This constant is much larger than the values that Zenil and his colleagues find for short objects, writes [Paul Vitányi](#vitanyi-2020) (2020), and so the results are probably swamped by it. The method, he says, can suggest something but cannot be proved right. Zenil [replied](#zenil-2020) that every method has such a constant, that the order from simple to complicated remains much the same on other machines, and that the results can be tested where they are used.

---

## References

- <span id="abrahao-2024"></span>**Abrahão, Felipe S.**, Santiago Hernández-Orozco, Narsis A. Kiani, Jesper Tegnér and Hector Zenil (2024). [Assembly Theory is an approximation to algorithmic complexity based on LZ compression that does not explain selection or evolution](https://doi.org/10.1371/journal.pcsy.0000014). *PLOS Complex Systems* 1(1): e0000014.
- <span id="delahaye-2012"></span>**[Delahaye, Jean-Paul](https://en.wikipedia.org/wiki/Jean-Paul_Delahaye)** and Hector Zenil (2012). [Numerical evaluation of algorithmic complexity for short strings: a glance into the innermost structure of randomness](https://doi.org/10.1016/j.amc.2011.10.006). *Applied Mathematics and Computation* 219(1): 63–77.
- <span id="gauvrit-2017"></span>**Gauvrit, Nicolas**, Hector Zenil, Fernando Soler-Toscano, Jean-Paul Delahaye and Peter Brugger (2017). [Human behavioral complexity peaks at age 25](https://doi.org/10.1371/journal.pcbi.1005408). *PLOS Computational Biology* 13(4): e1005408.
- <span id="hernandez-orozco-2018"></span>**Hernández-Orozco, Santiago**, Narsis A. Kiani and Hector Zenil (2018). [Algorithmically probable mutations reproduce aspects of evolution, such as convergence rate, genetic memory and modularity](https://doi.org/10.1098/rsos.180399). *Royal Society Open Science* 5(8): 180399.
- <span id="kempes-2025"></span>**Kempes, Christopher P.**, Michael Lachmann, Andrew Iannaccone, G. Matthew Fricke, M. Redwan Chowdhury, [Sara I. Walker](/positioning/persons/w/walker/) and [Leroy Cronin](/positioning/persons/c/cronin/) (2025). [Assembly theory and its relationship with computational complexity](https://doi.org/10.1038/s44260-025-00049-9). *npj Complexity* 2: 27.
- <span id="ozelim-2026"></span>**Ozelim, Luan**, Abicumaran Uthamacumaran, Felipe S. Abrahão, Santiago Hernández-Orozco, Narsis A. Kiani, Jesper Tegnér, Francisco Hernández-Quiroz and Hector Zenil (2026). [Assembly theory collapses to dictionary compression and is rendered redundant by common statistical algorithms](https://doi.org/10.1038/s44260-026-00088-w). *npj Complexity* 3: 37.
- <span id="soler-toscano-2014"></span>**Soler-Toscano, Fernando**, Hector Zenil, Jean-Paul Delahaye and Nicolas Gauvrit (2014). [Calculating Kolmogorov complexity from the output frequency distributions of small Turing machines](https://doi.org/10.1371/journal.pone.0096223). *PLOS ONE* 9(5): e96223.
- <span id="solomonoff-1964"></span>**[Solomonoff, Ray J.](https://en.wikipedia.org/wiki/Ray_Solomonoff)** (1964). [A formal theory of inductive inference. Part I](https://doi.org/10.1016/S0019-9958(64)90223-2). *Information and Control* 7(1): 1–22.
- <span id="uthamacumaran-2024"></span>**Uthamacumaran, Abicumaran**, Felipe S. Abrahão, Narsis A. Kiani and Hector Zenil (2024). [On the salient limitations of the methods of assembly theory and their classification of molecular biosignatures](https://doi.org/10.1038/s41540-024-00403-y). *npj Systems Biology and Applications* 10: 82.
- <span id="vitanyi-2020"></span>**[Vitányi, Paul](https://en.wikipedia.org/wiki/Paul_Vit%C3%A1nyi)** (2020). [How incomputable is Kolmogorov complexity?](https://doi.org/10.3390/e22040408) *Entropy* 22(4): 408.
- <span id="zenil-2011"></span>**Zenil, Hector** (2011). [*Une approche expérimentale à la théorie algorithmique de la complexité*](https://theses.hal.science/tel-00839374). PhD thesis, Université de Lille 1.
- <span id="zenil-2018"></span>**Zenil, Hector**, Santiago Hernández-Orozco, Narsis A. Kiani, Fernando Soler-Toscano, Antonio Rueda-Toicen and Jesper Tegnér (2018). [A decomposition method for global evaluation of Shannon entropy and local estimations of algorithmic complexity](https://doi.org/10.3390/e20080605). *Entropy* 20(8): 605.
- <span id="zenil-2019"></span>**Zenil, Hector**, Narsis A. Kiani and others (2019). [An algorithmic information calculus for causal discovery and reprogramming systems](https://doi.org/10.1016/j.isci.2019.07.043). *iScience* 19: 1160–1172.
- <span id="zenil-2020"></span>**Zenil, Hector** (2020a). [A review of methods for estimating algorithmic complexity: options, challenges, and new directions](https://doi.org/10.3390/e22060612). *Entropy* 22(6): 612.
- <span id="zenil-2020b"></span>**Zenil, Hector**, Narsis A. Kiani, Felipe S. Abrahão and Jesper Tegnér (2020b). [Algorithmic information dynamics](http://www.scholarpedia.org/article/Algorithmic_Information_Dynamics). *Scholarpedia* 15(7): 53143.
- <span id="zenil-2023"></span>**Zenil, Hector**, Narsis A. Kiani and Jesper Tegnér (2023). [*Algorithmic Information Dynamics: A Computational Approach to Causality with Applications to Living Systems*](https://doi.org/10.1017/9781108596619). Cambridge: Cambridge University Press.
