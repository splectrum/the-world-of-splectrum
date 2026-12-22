---
layout: default
lastmod: 2026-05-26
title: "Hector Zenil (1979–)"
description: "Hector Zenil, complexity researcher: algorithmic information theory, causality, and the critique that assembly theory reduces to Kolmogorov complexity."
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Zenil

# Hector Zenil (1979–)

Hector Zenil, the computer scientist and complexity researcher of algorithmic information theory, was born in Mexico City. He took a BSc in mathematics from the National Autonomous University of Mexico (UNAM) and an MPhil in logic from the University of Paris 1 Panthéon-Sorbonne / ENS. He holds a double PhD: computer science from the University of Lille (LIFL) and philosophy from the Sorbonne, working on experimental algorithmic information theory. He was awarded French citizenship for academic merit. He did postdoctoral work at the Behavioural and Evolutionary Theory Lab, University of Sheffield. His Lille thesis is [*Une approche expérimentale à la théorie algorithmique de la complexité*](#zenil-2011) (2011).

He was a faculty member in the Department of Computer Science at the University of Oxford (senior researcher, John Templeton Principal Investigator) and a researcher at the Machine Learning Group, Department of Chemical Engineering and Biotechnology, University of Cambridge. He co-led the Algorithmic Dynamics Lab at the Karolinska Institute (Stockholm) with Narsis Kiani, applying algorithmic information dynamics to systems biology. He is currently Associate Professor / Senior Lecturer at King's College London, School of Biomedical Engineering & Imaging Sciences, Faculty of Life Science & Medicine and King's Institute for Artificial Intelligence. He was appointed as one of ten independent AI scientific advisors to the Alan Turing Institute. He is editor of the journal *Complex Systems*.

He is founder and director of the Online Algorithmic Complexity Calculator (OACC), a computational tool that estimates algorithmic complexity for short strings and small objects where traditional compression methods fail, and co-founder of the Algorithmic Nature Group.

---

## Algorithmic information theory and its applications

Zenil's programme bridges the gap between the theoretical framework of algorithmic complexity ([Kolmogorov](/positioning/persons/k/kolmogorov/)-Solomonoff-Chaitin complexity — the theoretical minimum description length of an object — which is in general uncomputable) and practical applications in science.

**The Coding Theorem Method (CTM).** A method for estimating the algorithmic complexity of short strings and small objects by using the output distributions of small Turing machines. Traditional compression algorithms (LZ, gzip) fail on short strings because they need statistical regularity to compress; the CTM provides estimates where compression cannot. This addresses a real limitation: many objects of scientific interest — gene sequences, network motifs, small molecules — are too short for compression-based approximation to work. The method is set out in "[Calculating Kolmogorov complexity from the output frequency distributions of small Turing machines](#soler-toscano-2014)" (2014).

**Block Decomposition Method (BDM).** An extension of CTM that handles larger objects by decomposing them into small blocks, estimating each block's algorithmic complexity via CTM, and aggregating. BDM allows algorithmic complexity estimation for objects of arbitrary size while retaining the short-string accuracy of CTM where it matters most. The method is set out in "[A decomposition method for global evaluation of Shannon entropy and local estimations of algorithmic complexity](#zenil-2018)" (2018).

**Algorithmic causality.** Applications of algorithmic information dynamics to causal inference — using perturbation analysis and complexity changes to identify causal structure in networks and biological systems. Published applications in systems biology, genomics, and network science. With Narsis Kiani and Jesper Tegnér he wrote [*Algorithmic Information Dynamics: A Computational Approach to Causality with Applications to Living Systems*](#zenil-2023) (2023).

---

## The assembly theory critique

Since 2022 Zenil and collaborators — [Felipe Abrahão, Santiago Hernández-Orozco, Narsis Kiani, Jesper Tegnér](#abrahao-2024), [Allen Uthamacumaran](#uthamacumaran-2024) — have pursued a sustained critique of [assembly theory](/positioning/subjects/a/assembly-theory/), the framework of [Lee Cronin](/positioning/persons/c/cronin/) and [Sara Imari Walker](/positioning/persons/w/walker/), with multiple peer-reviewed papers since 2024. The [AIT debate](/positioning/subjects/a/assembly-theory/the-algorithmic-information-theory-debate/) carries the full treatment.

The critique operates on three levels:

**Technical.** The assembly index is mathematically equivalent to a restricted version of LZ compression, which is itself an approximation to Kolmogorov complexity. The assembly index calculation is equivalent to the size of a compressing context-free grammar. In the critics' assessment, assembly theory constitutes a weak version of algorithmic complexity.

**Empirical.** The same molecular discrimination achieved by assembly index — separating biological from abiotic samples — can be reproduced using Shannon entropy and standard compression algorithms. The critics demonstrated this using a substantially larger chemical dataset than the assembly theory authors' original sample.

**Framing.** Assembly theory makes broad unification claims that are not warranted by the formal novelty of the framework, and relies on definitions from complexity theory used without attribution.

[Christopher Kempes and Michael Lachmann](#kempes-2025) of the Santa Fe Institute led the formal response, with Iannaccone, Fricke, Chowdhury, Walker and Cronin, in "Assembly theory and its relationship with computational complexity" (*npj Complexity*, 2025). Assembly theory's defenders reply that their measure is mechanistically grounded in physical joining operations, not in abstract symbol manipulation, and that Zenil's critique does not engage that distinction on its own terms. Whether the physical grounding matters — whether a materially grounded measure does different scientific work from a formally equivalent but physically ungrounded one — is the open question at the centre of the debate. The exchange is ongoing.

---

## References

- <span id="abrahao-2024"></span>**Abrahão, Felipe S.**, Santiago Hernández-Orozco, Narsis A. Kiani, Jesper Tegnér and Hector Zenil (2024). [Assembly Theory is an approximation to algorithmic complexity based on LZ compression that does not explain selection or evolution](https://doi.org/10.1371/journal.pcsy.0000014). *PLOS Complex Systems* 1(1): e0000014.
- <span id="kempes-2025"></span>**Kempes, Christopher P.**, Michael Lachmann, Andrew Iannaccone, G. Matthew Fricke, M. Redwan Chowdhury, [Sara I. Walker](/positioning/persons/w/walker/) and [Leroy Cronin](/positioning/persons/c/cronin/) (2025). [Assembly theory and its relationship with computational complexity](https://doi.org/10.1038/s44260-025-00049-9). *npj Complexity* 2: 27.
- <span id="soler-toscano-2014"></span>**Soler-Toscano, Fernando**, Hector Zenil, Jean-Paul Delahaye and Nicolas Gauvrit (2014). [Calculating Kolmogorov complexity from the output frequency distributions of small Turing machines](https://doi.org/10.1371/journal.pone.0096223). *PLOS ONE* 9(5): e96223.
- <span id="uthamacumaran-2024"></span>**Uthamacumaran, Abicumaran**, Felipe S. Abrahão, Narsis A. Kiani and Hector Zenil (2024). [On the salient limitations of the methods of assembly theory and their classification of molecular biosignatures](https://doi.org/10.1038/s41540-024-00403-y). *npj Systems Biology and Applications* 10: 82.
- <span id="zenil-2011"></span>**Zenil, Hector** (2011). [*Une approche expérimentale à la théorie algorithmique de la complexité*](https://theses.hal.science/tel-00839374). PhD thesis, Université de Lille 1.
- <span id="zenil-2018"></span>**Zenil, Hector**, Santiago Hernández-Orozco, Narsis A. Kiani, Fernando Soler-Toscano, Antonio Rueda-Toicen and Jesper Tegnér (2018). [A decomposition method for global evaluation of Shannon entropy and local estimations of algorithmic complexity](https://doi.org/10.3390/e20080605). *Entropy* 20(8): 605.
- <span id="zenil-2023"></span>**Zenil, Hector**, Narsis A. Kiani and Jesper Tegnér (2023). [*Algorithmic Information Dynamics: A Computational Approach to Causality with Applications to Living Systems*](https://doi.org/10.1017/9781108596619). Cambridge: Cambridge University Press.
