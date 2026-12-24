---
layout: default
lastmod: 2026-12-16
title: "Charles Bennett (1943–)"
description: "American physicist Charles Bennett: reversible computation, Maxwell's demon, quantum teleportation and cryptography, logical depth."
summary: 'An IBM physicist who showed that any computation can be done reversibly (1973), placing its thermodynamic cost in erasure, and applied this to Maxwell''s demon. With Brassard he founded quantum cryptography (BB84); known also for quantum teleportation (1993) and logical depth.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Bennett

# Charles Bennett (1943–)

Charles Bennett, the IBM physicist of reversible computation and quantum information, was born in 1943 in New York City. He was educated at Brandeis University (BS in chemistry, 1964) and took his PhD at Harvard University (1971), under [David Turnbull](https://en.wikipedia.org/wiki/David_Turnbull_(materials_scientist)), working on the simulation of molecular dynamics. He joined IBM Research at the Thomas J. Watson Research Center in Yorktown Heights, New York (1972), where he has remained for his entire career — an IBM Fellow since 1995.

Bennett's early work was in the thermodynamics of computation, extending [Landauer](/positioning/persons/l/landauer/)'s programme. From the late 1970s onward, he turned to quantum information — becoming, with [Gilles Brassard](https://en.wikipedia.org/wiki/Gilles_Brassard), one of the founders of quantum cryptography, and contributing fundamental results in quantum teleportation, quantum entanglement distillation, and quantum complexity theory. He received the Wolf Prize in Physics (2018, shared with Brassard) and the Breakthrough Prize in Fundamental Physics (2023).

---

## Reversible computation and Maxwell's demon

**Landauer's principle** (1961) holds that erasing one bit of information dissipates at least k_B T ln 2 of energy. [Landauer](#landauer-1961) argued that logically irreversible operations — operations that lose information (an AND gate, for example, takes two input bits and produces one output bit; the input cannot be recovered from the output) — must generate heat. Landauer thought that computers cannot do without such operations. Is computation then inherently irreversible, or is the irreversibility a feature only of specific logical operations?

**[Bennett's answer](#bennett-1973)** (1973): computation is not inherently irreversible. Any computation that can be performed by a Turing machine can also be performed by a reversible Turing machine — one that never erases information and therefore need not dissipate energy. The construction is explicit: run the computation forward, copy the output, then run the computation backward (undoing all intermediate steps), leaving only the input and the output. The intermediate results are uncomputed rather than erased. The overhead of uncomputing intermediate results — running the computation backward — adds time and space costs.

[Bennett](#bennett-1982) drew the implication for [Maxwell](/positioning/persons/m/maxwell/)'s demon in 1982: the demon's observation of molecules (gathering information) can in principle be done reversibly and without thermodynamic cost. But the demon's memory is finite. Eventually the demon must erase its accumulated records to make room for new observations — and that erasure, by Landauer's principle, generates at least as much entropy as the demon's sorting saved. On this argument the second law of [thermodynamics](/positioning/subjects/t/thermodynamics/) is preserved, and the critical step is not measurement (as [Leo Szilard](#szilard-1929) had proposed in 1929) but erasure. The answer became the standard one.

[John Earman and John Norton](#earman-1998) contested the argument in "Exorcist XIV: The Wrath of Maxwell's Demon" (in two parts, [1998](#earman-1998) and [1999](#earman-1999)): if the demon is a system already governed by the second law, nothing about information is needed to save the law; if it is not, no cost of processing information can save it. [Bennett replied](#bennett-2003) in 2003 that they make the point "with some justice", and that Landauer's principle is "in a sense" a "straightforward consequence or restatement of the Second Law", but that it "still has considerable pedagogic and explanatory power". [Norton](#norton-2005) answered in 2005 that Bennett's extension of the principle to the merging of computational paths fails for the same reasons as the original.

---

## Quantum information

Bennett later became a founding figure of quantum information science, contributing to the development of quantum teleportation, quantum key distribution, and the theory of quantum error correction.

**Quantum key distribution** (BB84 protocol, 1984, [with Brassard](#bennett-1984)). The conceptual precursor was [Stephen Wiesner](#wiesner-1983)'s conjugate-coding idea (c. 1968–70): Wiesner proposed encoding information in quantum states chosen from conjugate bases — a scheme for quantum money that could not be counterfeited because measuring the quantum state in the wrong basis destroys the information. Wiesner's paper could not find a publisher for over a decade (it finally appeared in *SIGACT News* in 1983). Bennett, who knew of Wiesner's ideas through their personal connection, recognised with Brassard that conjugate coding could be turned into a practical key-distribution protocol. BB84 uses the polarisation states of individual photons, chosen from two conjugate bases; the security rests on the laws of quantum mechanics — any eavesdropper attempting to intercept and measure the photons disturbs them in a way that the communicating parties can detect. The protocol does not require computational assumptions about the difficulty of factoring or other mathematical problems; its security is guaranteed by physics. BB84 was the first practical quantum cryptography scheme and remains the basis of commercial quantum key distribution systems. BB84 is rigorously proven secure given ideal quantum operations; practical implementations face engineering challenges — photon loss, detector imperfections, side-channel attacks — that the theoretical protocol does not address.

**Quantum teleportation** (1993, with [Brassard, Claude Crépeau, Richard Jozsa, Asher Peres, and William Wootters](#bennett-1993)). A protocol by which the complete quantum state of a particle can be transmitted from one location to another using a shared entangled pair and a classical communication channel. The original particle's state is destroyed in the process (no-cloning theorem); the receiving particle acquires the state exactly. No matter or energy is transmitted faster than light — the classical communication channel is needed to complete the protocol. The result was experimentally confirmed in 1997 and has become a central operation in quantum computation and quantum networking.

**Entanglement distillation.** [Bennett and collaborators](#bennett-1996) showed that noisy, partially entangled quantum states can be "distilled" into a smaller number of highly entangled states through local operations and classical communication — an essential tool for practical quantum communication over imperfect channels.

---

## Logical depth

Bennett's other major original contribution sits outside both the thermodynamics-of-computation work and the quantum-information programme. "[Logical depth](#bennett-1988)" (1988) is a measure of organised complexity — roughly, the computational time required to produce an object from its shortest description (its minimal programme). The measure distinguishes three kinds of objects: random objects (incompressible — long descriptions, but trivially generated), simple objects (short descriptions, quickly generated), and deep objects (short descriptions that require long computation to execute). A crystal is shallow: it has a short description and is quickly generated. A random string is shallow too: it has no shorter description than itself, but producing it from that description (copying it) is trivial. A genome, a well-adapted organism, or a work of mathematics is deep: the shortest description that specifies it requires a long computation to unpack.

Logical depth was proposed as a formal counterpart to the intuitive notion of "organised complexity" — the kind of structure that is neither random nor simple but carries the marks of a long causal history. The measure has been discussed in complexity theory and in conversations about the nature of biological organisation, though it has not become a standard computational tool in the way that [Kolmogorov complexity](/positioning/persons/k/kolmogorov/) has. Whether depth captures what is distinctive about biological and cognitive complexity — or whether the computational framing misses something about the kind of organisation that living systems exhibit — is an open question.

---

## References

- <span id="bennett-1973"></span>**Bennett, Charles H.** (1973). [Logical reversibility of computation](https://doi.org/10.1147/rd.176.0525). *IBM Journal of Research and Development* 17(6): 525–532.
- <span id="bennett-1982"></span>**Bennett, Charles H.** (1982). [The thermodynamics of computation — a review](https://doi.org/10.1007/BF02084158). *International Journal of Theoretical Physics* 21(12): 905–940.
- <span id="bennett-1984"></span>**Bennett, Charles H.** and [Gilles Brassard](https://en.wikipedia.org/wiki/Gilles_Brassard) (1984). Quantum cryptography: public key distribution and coin tossing. In *Proceedings of the IEEE International Conference on Computers, Systems and Signal Processing*, Bangalore, 175–179 (linked: the [reprint](https://doi.org/10.1016/j.tcs.2014.05.025) in *Theoretical Computer Science* 560: 7–11, 2014).
- <span id="bennett-1988"></span>**Bennett, Charles H.** (1988). Dissipation, information, computational complexity and the definition of organization. In David Pines (ed.), *Emerging Syntheses in Science*. Redwood City, CA: Addison-Wesley.
- <span id="bennett-1993"></span>**Bennett, Charles H.**, [Gilles Brassard](https://en.wikipedia.org/wiki/Gilles_Brassard), [Claude Crépeau](https://en.wikipedia.org/wiki/Claude_Cr%C3%A9peau), [Richard Jozsa](https://en.wikipedia.org/wiki/Richard_Jozsa), [Asher Peres](https://en.wikipedia.org/wiki/Asher_Peres) and [William K. Wootters](https://en.wikipedia.org/wiki/William_Wootters) (1993). [Teleporting an unknown quantum state via dual classical and Einstein-Podolsky-Rosen channels](https://doi.org/10.1103/PhysRevLett.70.1895). *Physical Review Letters* 70(13): 1895–1899.
- <span id="bennett-1996"></span>**Bennett, Charles H.**, [Gilles Brassard](https://en.wikipedia.org/wiki/Gilles_Brassard), [Sandu Popescu](https://en.wikipedia.org/wiki/Sandu_Popescu), Benjamin Schumacher, John A. Smolin and William K. Wootters (1996). [Purification of noisy entanglement and faithful teleportation via noisy channels](https://doi.org/10.1103/PhysRevLett.76.722). *Physical Review Letters* 76(5): 722–725.
- <span id="bennett-2003"></span>**Bennett, Charles H.** (2003). [Notes on Landauer's principle, reversible computation, and Maxwell's Demon](https://doi.org/10.1016/S1355-2198%2803%2900039-X). *Studies in History and Philosophy of Modern Physics* 34(3): 501–510.
- <span id="earman-1998"></span>**[Earman, John](https://en.wikipedia.org/wiki/John_Earman)** and [John D. Norton](https://en.wikipedia.org/wiki/John_D._Norton) (1998). [Exorcist XIV: the wrath of Maxwell's demon. Part I. From Maxwell to Szilard](https://doi.org/10.1016/S1355-2198%2898%2900023-9). *Studies in History and Philosophy of Modern Physics* 29(4): 435–471.
- <span id="earman-1999"></span>**[Earman, John](https://en.wikipedia.org/wiki/John_Earman)** and [John D. Norton](https://en.wikipedia.org/wiki/John_D._Norton) (1999). [Exorcist XIV: the wrath of Maxwell's demon. Part II. From Szilard to Landauer and beyond](https://doi.org/10.1016/S1355-2198%2898%2900026-4). *Studies in History and Philosophy of Modern Physics* 30(1): 1–40.
- <span id="landauer-1961"></span>**[Landauer, Rolf](/positioning/persons/l/landauer/)** (1961). [Irreversibility and heat generation in the computing process](https://doi.org/10.1147/rd.53.0183). *IBM Journal of Research and Development* 5(3): 183–191.
- <span id="norton-2005"></span>**[Norton, John D.](https://en.wikipedia.org/wiki/John_D._Norton)** (2005). [Eaters of the lotus: Landauer's principle and the return of Maxwell's demon](https://doi.org/10.1016/j.shpsb.2004.12.002). *Studies in History and Philosophy of Modern Physics* 36(2): 375–411.
- <span id="szilard-1929"></span>**[Szilard, Leo](https://en.wikipedia.org/wiki/Leo_Szilard)** (1929). [Über die Entropieverminderung in einem thermodynamischen System bei Eingriffen intelligenter Wesen](https://doi.org/10.1007/BF01341281). *Zeitschrift für Physik* 53(11–12): 840–856.
- <span id="wiesner-1983"></span>**[Wiesner, Stephen](https://en.wikipedia.org/wiki/Stephen_Wiesner)** (1983). [Conjugate coding](https://doi.org/10.1145/1008908.1008920). *ACM SIGACT News* 15(1): 78–88.

---

See also: [Information and Computation](/positioning/subjects/t/thermodynamics/information-and-computation/)
