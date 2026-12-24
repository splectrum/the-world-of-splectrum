---
layout: default
lastmod: 2026-12-24
title: "Charles Bennett (1943–)"
description: "Charles Bennett: reversible computing, Maxwell's demon, quantum cryptography, quantum teleportation, and logical depth as a measure of complexity."
summary: 'Charles Bennett is the American physicist who showed that computing need not throw information away, and so has no least amount of heat that it must give off (*reversible computing*). From this he argued that *Maxwell''s demon* cannot beat the second law, because it must clear its memory. With Gilles Brassard he found how to share a secret key that a law of physics protects (*quantum cryptography*), and with others how to pass on the state of a particle (*teleportation*). He also proposed a measure of organised complexity (*logical depth*).'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Bennett

# Charles Bennett (1943–)

{% include person-summary.html %}

[Bennett](https://en.wikipedia.org/wiki/Charles_H._Bennett_(physicist)) was born in New York in 1943. He studied chemistry at Brandeis and took his doctorate at Harvard in 1971. Since the early 1970s he has worked at IBM Research. In 2026 he and Gilles Brassard were named for the Turing Award, the highest prize in computing ([IBM](#ibm-2026)).

---

## Computing and heat

**Reversible computing** is computing in which no information is lost. [Rolf Landauer](/positioning/persons/l/landauer/) had held that a computer must lose information in some steps, and that each loss gives off heat (*Landauer's principle*, [1961](#landauer-1961)). Bennett showed that every computation can be arranged so that nothing is lost: the machine keeps its in-between results, copies the answer, and runs backwards ([1973](#bennett-1973)). Then nothing forces it to give off a least amount of heat, if it works slowly enough ([2003](#bennett-2003)).

**Maxwell's demon** is an imagined being that sorts fast and slow molecules and so seems to break the second law of thermodynamics. It can look at a molecule at no cost, Bennett argued. But it must clear its memory again and again. By Landauer's principle, he argued, this costs at least as much as the sorting has gained, and so the second law holds ([1982](#bennett-1982)). Before him most had put the cost in the looking. Oliver Penrose had given a similar argument in 1970. More is told under [information and computation](/positioning/subjects/t/thermodynamics/information-and-computation/).

---

## Quantum information

**Quantum cryptography.** Two people make a secret key by sending single particles of light. Whoever listens in disturbs them, and this can be noticed. So a law of physics keeps the secret, not a sum that is hard to do. With Brassard, Bennett set out the first practical method in [1984](#bennett-1984), known as *BB84*. The idea came from [Stephen Wiesner](#wiesner-1983), who had thought of money that cannot be forged, because measuring it disturbs it (printed 1983).

**Quantum teleportation** carries the exact state of a particle over to another far away. It needs a linked (*entangled*) pair of particles and an ordinary message, so nothing goes faster than light. The first particle loses its state. Bennett, Brassard and four others described it in [1993](#bennett-1993).

**Entanglement distillation.** From many weakly entangled pairs one can make fewer strongly entangled ones ([1996](#bennett-1996)).

---

## Complexity

**Logical depth** is the time it takes to compute a thing from its shortest description ([1988](#bennett-1988)). Something wholly regular takes little time. So does something wholly random, since its shortest description is the thing itself. What takes long is *deep*. Depth is meant to measure organisation, where [Kolmogorov](/positioning/persons/k/kolmogorov/) complexity measures randomness.

---

## Criticism

**Landauer's principle does not save the second law**, objected [John Earman and John Norton](#earman-1999) (1999). If the demon obeys the second law anyway, nothing about information is needed. If it does not, the principle cannot stop it. Bennett granted that they make the point "with some justice", but held that the principle still corrects the belief that every act of handling information must cost energy ([2003](#bennett-2003)).

---

## References

- <span id="bennett-1973"></span>**Bennett, Charles H.** (1973). [Logical reversibility of computation](https://doi.org/10.1147/rd.176.0525). *IBM Journal of Research and Development* 17(6): 525–532.
- <span id="bennett-1982"></span>**Bennett, Charles H.** (1982). [The thermodynamics of computation — a review](https://doi.org/10.1007/BF02084158). *International Journal of Theoretical Physics* 21(12): 905–940.
- <span id="bennett-1984"></span>**Bennett, Charles H.** and [Gilles Brassard](https://en.wikipedia.org/wiki/Gilles_Brassard) (1984). Quantum cryptography: public key distribution and coin tossing. In *Proceedings of the IEEE International Conference on Computers, Systems and Signal Processing*, Bangalore, 175–179 (linked: the [reprint](https://doi.org/10.1016/j.tcs.2014.05.025) in *Theoretical Computer Science* 560: 7–11, 2014).
- <span id="bennett-1988"></span>**Bennett, Charles H.** (1988). Logical depth and physical complexity. In Rolf Herken (ed.), *The Universal Turing Machine: A Half-Century Survey*, 227–257. Oxford: Oxford University Press.
- <span id="bennett-1993"></span>**Bennett, Charles H.**, [Gilles Brassard](https://en.wikipedia.org/wiki/Gilles_Brassard), [Claude Crépeau](https://en.wikipedia.org/wiki/Claude_Cr%C3%A9peau), [Richard Jozsa](https://en.wikipedia.org/wiki/Richard_Jozsa), [Asher Peres](https://en.wikipedia.org/wiki/Asher_Peres) and [William K. Wootters](https://en.wikipedia.org/wiki/William_Wootters) (1993). [Teleporting an unknown quantum state via dual classical and Einstein-Podolsky-Rosen channels](https://doi.org/10.1103/PhysRevLett.70.1895). *Physical Review Letters* 70(13): 1895–1899.
- <span id="bennett-1996"></span>**Bennett, Charles H.**, [Gilles Brassard](https://en.wikipedia.org/wiki/Gilles_Brassard), [Sandu Popescu](https://en.wikipedia.org/wiki/Sandu_Popescu), Benjamin Schumacher, John A. Smolin and William K. Wootters (1996). [Purification of noisy entanglement and faithful teleportation via noisy channels](https://doi.org/10.1103/PhysRevLett.76.722). *Physical Review Letters* 76(5): 722–725.
- <span id="bennett-2003"></span>**Bennett, Charles H.** (2003). [Notes on Landauer's principle, reversible computation, and Maxwell's Demon](https://doi.org/10.1016/S1355-2198%2803%2900039-X). *Studies in History and Philosophy of Modern Physics* 34(3): 501–510 ([preprint](https://arxiv.org/abs/physics/0210005)).
- <span id="earman-1999"></span>**[Earman, John](https://en.wikipedia.org/wiki/John_Earman)** and [John D. Norton](https://en.wikipedia.org/wiki/John_D._Norton) (1999). [Exorcist XIV: the wrath of Maxwell's demon. Part II. From Szilard to Landauer and beyond](https://doi.org/10.1016/S1355-2198%2898%2900026-4). *Studies in History and Philosophy of Modern Physics* 30(1): 1–40.
- <span id="ibm-2026"></span>**IBM** (2026). [IBM Fellow and quantum pioneer Charles H. Bennett receives A.M. Turing Award](https://newsroom.ibm.com/2026-03-18-ibm-fellow-and-quantum-pioneer-charles-h-bennett-receives-a-m-turing-award-computings-highest-honor). Press release, 18 March 2026.
- <span id="landauer-1961"></span>**[Landauer, Rolf](/positioning/persons/l/landauer/)** (1961). [Irreversibility and heat generation in the computing process](https://doi.org/10.1147/rd.53.0183). *IBM Journal of Research and Development* 5(3): 183–191.
- <span id="wiesner-1983"></span>**[Wiesner, Stephen](https://en.wikipedia.org/wiki/Stephen_Wiesner)** (1983). [Conjugate coding](https://doi.org/10.1145/1008908.1008920). *ACM SIGACT News* 15(1): 78–88.

---

See also: [Information and Computation](/positioning/subjects/t/thermodynamics/information-and-computation/) · [Kolmogorov](/positioning/persons/k/kolmogorov/)
