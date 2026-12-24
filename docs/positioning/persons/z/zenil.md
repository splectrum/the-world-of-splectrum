---
layout: default
lastmod: 2026-12-23
title: "Hector Zenil (1979–)"
description: "Hector Zenil: how to measure the simplicity of short things, making up chance, taking one piece away, and the debate on assembly theory."
summary: 'A computer scientist and complexity researcher in algorithmic information theory, who developed the Coding Theorem and Block Decomposition methods for estimating Kolmogorov complexity. With collaborators he argues that assembly theory is a weak version of algorithmic complexity.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Zenil

# Hector Zenil (1979–)

[Hector Zenil](https://www.kcl.ac.uk/people/hector-zenil), who works on how one can measure the simplicity of things, took one doctorate in computer science at Lille in 2011, with [a thesis](#zenil-2011) under Jean-Paul Delahaye, and another in logic and epistemology in Paris. He led a laboratory at the Karolinska Institute in Stockholm and did research at Oxford and Cambridge. Since 2024 he has been at King's College London.

---

## The question

Write the numbers one after another: 1234567 and so on. A statistician counts how often each figure comes, finds nothing regular, and says that this is pure disorder. But a very small program can write it: always add one. The same is true of the digits of π.

So there are two ways of asking how simple something is. One can count what repeats. Or one can ask how short the shortest program is that produces it. The second is the better question. It is called *algorithmic complexity*, or complexity in the sense of [Andrei Kolmogorov](/positioning/persons/k/kolmogorov/). But nobody can answer it in general, and this has been proved.

What does one do then? One takes a program that makes files smaller, and sees how small the thing becomes. Zenil has two objections. Such programs find what repeats, and not much else. And with something very short they fail altogether, for the small file must also contain the instructions for unpacking it.

---

## Two methods

**Let them all run.** With Delahaye and others he turned the question round ([2014](#soler-toscano-2014)). Do not seek the shortest program for this row of noughts and ones. Take all the small programs there are, let them run, and count what comes out. What very many of them produce is simple. What hardly any produce is not. That the two go together is a theorem of Leonid Levin: what has many long descriptions also has a short one.

They did this for all Turing machines of a certain size. There are more than twenty million million of them. Many would never stop. For slightly smaller machines it was known how long the slowest one takes that does stop. For these it was not, so they gave up waiting after five hundred steps, and a test showed that this loses very few. In the end they had a table with nearly all rows of up to about a dozen figures.

**Cut it into pieces.** For anything longer the table is not enough. So one cuts it into small blocks, looks up each one, and adds ([2018](#zenil-2018)). A block that comes again costs almost nothing. The row 001101011010 looks like chance to the usual methods. But many small machines write it, and so this method finds it simple.

---

## What one can do with it

**Making up chance.** Invent a row of heads and tails that looks as if somebody had really tossed a coin. This is harder than one thinks. More than 3,400 people between 4 and 91 tried it, and similar things with dice and cards ([Nicolas Gauvrit, Zenil and others](#gauvrit-2017), 2017). The rows are so short that the older methods could not judge them. Measured in this way, people are best at it at twenty-five. From sixty on it becomes clearly harder.

**Take one piece away.** When the barometer falls, a storm is coming. But the barometer does not make the storm. How does one find out what makes what? One should not only look but interfere, says Zenil. Describe a network by the small programs that could have produced it. Then take one connection away. If the description becomes longer, the connection belonged to what produced the network. If it becomes shorter, the connection was an extra, like a chance link between two orderly networks ([2019](#zenil-2019); with Narsis Kiani and Jesper Tegnér also in [a book](#zenil-2023) of 2023). They tried it on the genes of a bacterium, and report that genes of the two sorts have different tasks: upkeep, and specialisation.

**Mutations that are not quite blind.** In most models of evolution every change is equally probable. But suppose changes are more probable when a short program can bring them about. Then simple patterns come about more often. In small black and white pictures in the computer this led to the goal faster, if the goal had some order in it ([Santiago Hernández-Orozco, Kiani and Zenil](#hernandez-orozco-2018), 2018). If it had none, blind change tended to be faster. That something like this happened in the history of life is a supposition.

---

## Assembly theory

How does one recognise that something has come about through selection? [Assembly theory](/positioning/subjects/a/assembly-theory/) counts in how few steps one can put a molecule together, if one may use a piece again that one already has. Zenil and [his colleagues](#abrahao-2024) (2024) hold that this is nothing new. It is what a program does that makes files smaller. On the molecules of the authors themselves other well-known measures run closely parallel to theirs ([2024](#uthamacumaran-2024)).

[Christopher Kempes and others](#kempes-2025) (2025) answer that it is not the same. There are rows for which the older measures give the same number and theirs does not. It is also a harder problem to compute. And they never wanted to measure how short a program is. Their number can be measured on real molecules, and that is what it is for. Zenil's side [replied](#ozelim-2026) in 2026 that these rows are too short and too special. In longer and more varied ones, they say, the difference disappears. The matter is not settled. [The debate has a page of its own](/positioning/subjects/a/assembly-theory/the-algorithmic-information-theory-debate/).

---

## A critic

**Does the number mean anything?** Levin's theorem holds only up to a constant. This constant is huge, writes [Paul Vitányi](#vitanyi-2020) (2020), much more than 100 bits, and the values found for short rows are below about 20. So they are probably swamped by it. So the method can suggest something, but it cannot be proved to be right. Yet some applications use it, he adds.

Zenil [replied](#zenil-2020) in the same year that every method has this trouble, the older ones too. For short rows there was nothing else at all. And if one takes other machines, the order from simple to complicated remains much the same. In practice one must give up something of the theory. Whether the method works must be tested where it is used, he says. That the constant is under control he does not claim.

---

## References

- <span id="abrahao-2024"></span>**Abrahão, Felipe S.**, Santiago Hernández-Orozco, Narsis A. Kiani, Jesper Tegnér and Hector Zenil (2024). [Assembly Theory is an approximation to algorithmic complexity based on LZ compression that does not explain selection or evolution](https://doi.org/10.1371/journal.pcsy.0000014). *PLOS Complex Systems* 1(1): e0000014.
- <span id="gauvrit-2017"></span>**Gauvrit, Nicolas**, Hector Zenil, Fernando Soler-Toscano, Jean-Paul Delahaye and Peter Brugger (2017). [Human behavioral complexity peaks at age 25](https://doi.org/10.1371/journal.pcbi.1005408). *PLOS Computational Biology* 13(4): e1005408.
- <span id="hernandez-orozco-2018"></span>**Hernández-Orozco, Santiago**, Narsis A. Kiani and Hector Zenil (2018). [Algorithmically probable mutations reproduce aspects of evolution, such as convergence rate, genetic memory and modularity](https://doi.org/10.1098/rsos.180399). *Royal Society Open Science* 5(8): 180399.
- <span id="kempes-2025"></span>**Kempes, Christopher P.**, Michael Lachmann, Andrew Iannaccone, G. Matthew Fricke, M. Redwan Chowdhury, [Sara I. Walker](/positioning/persons/w/walker/) and [Leroy Cronin](/positioning/persons/c/cronin/) (2025). [Assembly theory and its relationship with computational complexity](https://doi.org/10.1038/s44260-025-00049-9). *npj Complexity* 2: 27.
- <span id="ozelim-2026"></span>**Ozelim, Luan**, Abicumaran Uthamacumaran, Felipe S. Abrahão, Santiago Hernández-Orozco, Narsis A. Kiani, Jesper Tegnér, Francisco Hernández-Quiroz and Hector Zenil (2026). [Assembly theory collapses to dictionary compression and is rendered redundant by common statistical algorithms](https://doi.org/10.1038/s44260-026-00088-w). *npj Complexity* 3: 37.
- <span id="soler-toscano-2014"></span>**Soler-Toscano, Fernando**, Hector Zenil, Jean-Paul Delahaye and Nicolas Gauvrit (2014). [Calculating Kolmogorov complexity from the output frequency distributions of small Turing machines](https://doi.org/10.1371/journal.pone.0096223). *PLOS ONE* 9(5): e96223.
- <span id="uthamacumaran-2024"></span>**Uthamacumaran, Abicumaran**, Felipe S. Abrahão, Narsis A. Kiani and Hector Zenil (2024). [On the salient limitations of the methods of assembly theory and their classification of molecular biosignatures](https://doi.org/10.1038/s41540-024-00403-y). *npj Systems Biology and Applications* 10: 82.
- <span id="vitanyi-2020"></span>**[Vitányi, Paul](https://en.wikipedia.org/wiki/Paul_Vit%C3%A1nyi)** (2020). [How incomputable is Kolmogorov complexity?](https://doi.org/10.3390/e22040408) *Entropy* 22(4): 408.
- <span id="zenil-2011"></span>**Zenil, Hector** (2011). [*Une approche expérimentale à la théorie algorithmique de la complexité*](https://theses.hal.science/tel-00839374). PhD thesis, Université de Lille 1.
- <span id="zenil-2018"></span>**Zenil, Hector**, Santiago Hernández-Orozco, Narsis A. Kiani, Fernando Soler-Toscano, Antonio Rueda-Toicen and Jesper Tegnér (2018). [A decomposition method for global evaluation of Shannon entropy and local estimations of algorithmic complexity](https://doi.org/10.3390/e20080605). *Entropy* 20(8): 605.
- <span id="zenil-2019"></span>**Zenil, Hector**, Narsis A. Kiani and others (2019). [An algorithmic information calculus for causal discovery and reprogramming systems](https://doi.org/10.1016/j.isci.2019.07.043). *iScience* 19: 1160–1172.
- <span id="zenil-2020"></span>**Zenil, Hector** (2020). [A review of methods for estimating algorithmic complexity: options, challenges, and new directions](https://doi.org/10.3390/e22060612). *Entropy* 22(6): 612.
- <span id="zenil-2023"></span>**Zenil, Hector**, Narsis A. Kiani and Jesper Tegnér (2023). [*Algorithmic Information Dynamics: A Computational Approach to Causality with Applications to Living Systems*](https://doi.org/10.1017/9781108596619). Cambridge: Cambridge University Press.

---

See also: [Kolmogorov](/positioning/persons/k/kolmogorov/)
