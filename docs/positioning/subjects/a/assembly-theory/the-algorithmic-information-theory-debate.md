---
layout: default
lastmod: 2026-05-26
title: "Assembly Theory — The Algorithmic Information Theory Debate"
description: "The debate over whether assembly theory is new mathematics or restates algorithmic information theory: Zenil's critique and the Cronin and Walker defence."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Assembly Theory](/positioning/subjects/a/assembly-theory/) > The Algorithmic Information Theory Debate

# The Algorithmic Information Theory Debate

The most technically pointed challenge to assembly theory is the claim that it is mathematically subsumed by algorithmic information theory (AIT) — that the assembly index is not a new measure but a restricted version of an existing one, and that the theory's empirical findings are reproducible with established tools.

The debate is active across multiple peer-reviewed venues and is not resolved.

---

## The critique

[Hector Zenil](/positioning/persons/z/zenil/) and collaborators — Felipe Abrahão, Santiago Hernández-Orozco, Narsis Kiani, Jesper Tegnér, Abicumaran Uthamacumaran — have pursued the subsumption claim through multiple papers since 2022.

The central paper: [Abrahão et al.](#abrahao-2024) (2024), *PLOS Complex Systems*: ["Assembly Theory is an approximation to algorithmic complexity based on LZ compression that does not explain selection or evolution."](#abrahao-2024) Further papers: [Uthamacumaran, Abrahão, Kiani, Zenil](#uthamacumaran-2024) (2024), *npj Systems Biology and Applications*: ["On the salient limitations of the methods of assembly theory and their classification of molecular biosignatures."](#uthamacumaran-2024) They point to an earlier study of their own, on more than 15,000 compounds ([Zenil and others](#zenil-2018), 2018).

The core technical claim: the assembly index is mathematically equivalent to a restricted version of LZ compression, which is itself an approximation to [Kolmogorov](/positioning/persons/k/kolmogorov/)-Solomonoff-Chaitin algorithmic complexity. The assembly index calculation is equivalent to the size of a compressing context-free grammar. Assembly theory *"constitute[s] a weak version of algorithmic (Kolmogorov-Solomonoff-Chaitin) complexity"* ([Abrahão et al.](#abrahao-2024)).

The empirical claim: the same molecular discrimination achieved by assembly index — separating biological from abiotic samples — can be reproduced using Shannon entropy and standard compression algorithms. The 2024 paper reports this on the assembly theorists' own data.

The framing claim: assembly theory makes broad unification claims that are unsupported, and relies on definitions from complexity theory used without attribution.

---

## The defence

[Christopher Kempes and Michael Lachmann](#kempes-2025) of the Santa Fe Institute led the formal response, with [Iannaccone, Fricke, Chowdhury, Walker and Cronin](#kempes-2025), in ["Assembly theory and its relationship with computational complexity"](#kempes-2025) (*npj Complexity*, 2025). Three main lines:

**LZ compression fails at the interesting cases.** The equivalence claim is denied outright: strings with the same entropy can have different assembly indices, and computing the index is NP-complete, which the compression algorithms named are not. LZ compression is computable and bounded; Kolmogorov complexity is not. Claiming that assembly theory is "just" LZ compression misses what the theory is doing with the measure.

**Mechanism, not measure.** Assembly theory is mechanistically grounded in physical construction rather than algorithmic compression. The point of building measures in physics is to capture the mechanisms that produce objects. The assembly index is defined through physical joining operations, not through abstract symbol manipulation. The distinction between a physically grounded measure and a purely formal one is substantive, not cosmetic.

**Measurability.** The assembly index is experimentally measurable via mass spectrometry. Algorithmic complexity is not directly measurable for physical objects. The [empirical apparatus](/positioning/subjects/a/assembly-theory/the-biosignature-claim/) — mass spec, infrared, NMR — gives assembly theory something that abstract complexity measures do not provide: a bridge to the laboratory.

---

## The state of the debate

Zenil's side [replied](#ozelim-2026) in July 2026: the example is too special, on longer and more varied strings the index follows compression and entropy, and being hard to compute adds no explanatory power. The debate has not converged.

Whether the assembly index is mathematically subsumed by Kolmogorov complexity, or whether assembly theory is a mechanistically distinct framework that happens to share formal structure with compression-based measures, remains an open question in the peer-reviewed literature. The technical overlap is real; the question is whether the physical grounding makes a difference.

## References

- <span id="abrahao-2024"></span>**Abrahão, Felipe S.**, Santiago Hernández-Orozco, Narsis A. Kiani, Jesper Tegnér and [Hector Zenil](/positioning/persons/z/zenil/) (2024). [Assembly Theory is an approximation to algorithmic complexity based on LZ compression that does not explain selection or evolution](https://doi.org/10.1371/journal.pcsy.0000014). *PLOS Complex Systems* 1(1): e0000014. Quoted from the first preprint version, [arXiv:2403.06629v1](https://arxiv.org/abs/2403.06629v1) (11 March 2024), titled "Assembly Theory is a weak version of algorithmic complexity based on LZ compression that does not explain or quantify selection or evolution".
- <span id="kempes-2025"></span>**Kempes, Christopher P.**, Michael Lachmann, Andrew Iannaccone, G. Matthew Fricke, M. Redwan Chowdhury, [Sara I. Walker](/positioning/persons/w/walker/) and [Leroy Cronin](/positioning/persons/c/cronin/) (2025). [Assembly theory and its relationship with computational complexity](https://doi.org/10.1038/s44260-025-00049-9). *npj Complexity* 2: 27.
- <span id="ozelim-2026"></span>**Ozelim, Luan**, Abicumaran Uthamacumaran, Felipe S. Abrahão, Santiago Hernández-Orozco, Narsis A. Kiani, Jesper Tegnér, Francisco Hernández-Quiroz and Hector Zenil (2026). [Assembly theory collapses to dictionary compression and is rendered redundant by common statistical algorithms](https://doi.org/10.1038/s44260-026-00088-w). *npj Complexity* 3: 37.
- <span id="uthamacumaran-2024"></span>**Uthamacumaran, Abicumaran**, Felipe S. Abrahão, Narsis A. Kiani and [Hector Zenil](/positioning/persons/z/zenil/) (2024). [On the salient limitations of the methods of assembly theory and their classification of molecular biosignatures](https://doi.org/10.1038/s41540-024-00403-y). *npj Systems Biology and Applications* 10: 82.
- <span id="zenil-2018"></span>**[Zenil, Hector](/positioning/persons/z/zenil/)**, Narsis A. Kiani, Ming-mei Shang and Jesper Tegnér (2018). [Algorithmic complexity and reprogrammability of chemical structure networks](https://doi.org/10.1142/S0129626418500056). *Parallel Processing Letters* 28(1): 1850005.
