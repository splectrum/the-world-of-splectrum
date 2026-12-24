---
layout: default
lastmod: 2026-12-16
title: "Rolf Landauer (1927–1999)"
description: "Rolf Landauer, German-American physicist, held that information is physical and that erasing a bit has a minimum energy cost, Landauer's principle."
summary: 'A German-born physicist who spent his career at IBM and held that information is physical. Landauer''s principle (1961) sets a minimum energy cost on erasing a bit, used in the standard answer to Maxwell''s demon; he also gave the Landauer formula for conductance.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Landauer

# Rolf Landauer (1927–1999)

Rolf Landauer, the physicist of Landauer's principle, was born on 4 February 1927 in Stuttgart, Germany, into a Jewish family. He fled Nazi Germany with his parents in 1938, emigrating to the United States. He was an undergraduate at Harvard (BS, 1945) and took his PhD in physics at Harvard (1950), studying semiconductor physics. He joined IBM's Thomas J. Watson Research Center in Yorktown Heights, New York (1952), where he spent his entire career — forty-seven years — rising to IBM Fellow (1969), the company's highest technical distinction.

IBM in the 1950s through 1990s was one of the world's leading centres for condensed-matter physics and computer science, and Landauer's position there gave him sustained access to both communities. His early work was on electron transport in disordered media — the [Landauer formula](#landauer-1957) for conductance (relating a wire's resistance to its quantum-mechanical transmission properties) is a foundational result in mesoscopic physics, distinct from his information-thermodynamics work but equally influential within condensed-matter physics.

Landauer was known for his insistence on physical concreteness — the repeated demand that abstract concepts be grounded in physical implementations. "[Information is physical](#landauer-1991)" was not just a result but a methodological stance: he was suspicious of theorising that floated free of material substrates. "Information is not a disembodied abstract entity; it is always tied to a physical representation", Landauer wrote in [1996](#landauer-1996) (p. 188). He died on 27 April 1999 in Briarcliff Manor, New York.

---

## Landauer's principle and the thermodynamics of computation

"[Irreversibility and Heat Generation in the Computing Process](#landauer-1961)" (1961) is Landauer's central paper. The argument:

Computation involves logical operations. Some logical operations are logically irreversible — they lose information. An AND gate takes two input bits and produces one output bit; the output does not uniquely determine the inputs. The information about which specific input combination produced the output is erased.

Landauer argued that this logical irreversibility has a thermodynamic consequence: the erased information must be dissipated as heat. The minimum dissipation per bit erased is k_B T ln 2, where k_B is [Boltzmann](/positioning/persons/b/boltzmann/)'s constant. The amount is small (at room temperature, about 3 × 10⁻²¹ joules per bit — far below what any current technology approaches), but the principle connects the abstract concept of information to the physical processes of [thermodynamics](/positioning/subjects/t/thermodynamics/). He derived it from the connection between information and entropy: a bit of information corresponds to a factor of 2 in the number of microstates consistent with the macrostate; erasing it reduces the information-theoretic entropy of the computation and must therefore increase the thermodynamic entropy of the environment by at least the same amount.

The converse is also significant: logically reversible operations (operations that do not erase information) need not dissipate energy in principle. [Charles Bennett](#bennett-1973) extended this in 1973, showing that any computation can be performed using only logically reversible operations (reversible computing), so that, on Landauer's principle, the thermodynamic cost of computation lies not in the computation itself but in the erasure — the act of clearing the tape, resetting the register, discarding intermediate results.

In quantum information theory, information is carried by quantum states whose properties (superposition, entanglement, no-cloning) have no classical analogue. Whether Landauer's classical analysis extends straightforwardly to quantum information processing, or whether the quantum case requires fundamentally different principles, has been explored by Bennett, [David Deutsch](/positioning/persons/d/deutsch/), and others, with results that are partly confirmatory and partly revisionary. The thermodynamics of quantum computation is an active field that builds on Landauer.

---

## Maxwell's demon

[Maxwell](/positioning/persons/m/maxwell/)'s demon (1867) appeared to violate the second law of thermodynamics: a being that could observe individual molecules and sort them by speed could reduce entropy without doing work. [Leo Szilard](#szilard-1929) (1929) reformulated the problem in information-theoretic terms: the demon acquires information about each molecule, and this acquisition must have a thermodynamic cost. Landauer's [1961 paper](#landauer-1961) is about computers and does not discuss the demon, though it remarks that the arguments for a cost of measurement "do not define measurement very well": "The mere fact that two physical systems are coupled does not in itself require dissipation." [Bennett](#bennett-1982) applied the principle to the demon in 1982, arguing that the critical step is not the acquisition of information but its erasure. The demon must eventually erase its memory (its storage is finite), and the erasure — by Landauer's principle — dissipates at least as much entropy as the demon's sorting saves. On this argument the second law is preserved.

Experimental confirmation of Landauer's principle came in 2012, when [Antoine Bérut and colleagues](#berut-2012) measured the heat dissipated when a single bit of information was erased in a colloidal system, finding agreement with the Landauer bound. The result, they wrote, "demonstrates the intimate link between information theory and thermodynamics".

Experimental confirmation of the bound and the claim that the bound exorcises the demon are different claims, and the second is contested. [John Earman and John Norton](#earman-1998) argued in "Exorcist XIV: The Wrath of Maxwell's Demon" (in two parts, [1998](#earman-1998) and [1999](#earman-1999)) that Landauer's principle is neither necessary nor sufficient for the exorcism. Their charge is circularity in the standard derivations: the erasure cost is derived by assuming the second law holds, and the cost is then invoked to explain why the second law holds. [Bennett](#bennett-2003) replied in 2003, conceding a substantial part of the logical point while denying the conclusion.

---

## References

- <span id="bennett-1973"></span>**[Bennett, Charles H.](/positioning/persons/b/bennett/)** (1973). [Logical reversibility of computation](https://doi.org/10.1147/rd.176.0525). *IBM Journal of Research and Development* 17(6): 525–532.
- <span id="bennett-1982"></span>**[Bennett, Charles H.](/positioning/persons/b/bennett/)** (1982). [The thermodynamics of computation — a review](https://doi.org/10.1007/BF02084158). *International Journal of Theoretical Physics* 21(12): 905–940.
- <span id="bennett-2003"></span>**[Bennett, Charles H.](/positioning/persons/b/bennett/)** (2003). [Notes on Landauer's principle, reversible computation, and Maxwell's Demon](https://doi.org/10.1016/S1355-2198%2803%2900039-X). *Studies in History and Philosophy of Modern Physics* 34(3): 501–510.
- <span id="berut-2012"></span>**Bérut, Antoine**, Artak Arakelyan, Artyom Petrosyan, Sergio Ciliberto, Raoul Dillenschneider and Eric Lutz (2012). [Experimental verification of Landauer's principle linking information and thermodynamics](https://doi.org/10.1038/nature10872). *Nature* 483(7388): 187–189.
- <span id="earman-1998"></span>**[Earman, John](https://en.wikipedia.org/wiki/John_Earman)** and [John D. Norton](https://en.wikipedia.org/wiki/John_D._Norton) (1998). [Exorcist XIV: the wrath of Maxwell's demon. Part I. From Maxwell to Szilard](https://doi.org/10.1016/S1355-2198%2898%2900023-9). *Studies in History and Philosophy of Modern Physics* 29(4): 435–471.
- <span id="earman-1999"></span>**[Earman, John](https://en.wikipedia.org/wiki/John_Earman)** and [John D. Norton](https://en.wikipedia.org/wiki/John_D._Norton) (1999). [Exorcist XIV: the wrath of Maxwell's demon. Part II. From Szilard to Landauer and beyond](https://doi.org/10.1016/S1355-2198%2898%2900026-4). *Studies in History and Philosophy of Modern Physics* 30(1): 1–40.
- <span id="landauer-1957"></span>**Landauer, Rolf** (1957). [Spatial variation of currents and fields due to localized scatterers in metallic conduction](https://doi.org/10.1147/rd.13.0223). *IBM Journal of Research and Development* 1(3): 223–231.
- <span id="landauer-1961"></span>**Landauer, Rolf** (1961). [Irreversibility and heat generation in the computing process](https://doi.org/10.1147/rd.53.0183). *IBM Journal of Research and Development* 5(3): 183–191.
- <span id="landauer-1991"></span>**Landauer, Rolf** (1991). [Information is physical](https://doi.org/10.1063/1.881299). *Physics Today* 44(5): 23–29.
- <span id="landauer-1996"></span>**Landauer, Rolf** (1996). [The physical nature of information](https://doi.org/10.1016/0375-9601%2896%2900453-7). *Physics Letters A* 217(4–5): 188–193.
- <span id="szilard-1929"></span>**[Szilard, Leo](https://en.wikipedia.org/wiki/Leo_Szilard)** (1929). [Über die Entropieverminderung in einem thermodynamischen System bei Eingriffen intelligenter Wesen](https://doi.org/10.1007/BF01341281). *Zeitschrift für Physik* 53(11–12): 840–856.

---

See also: [Information and Computation](/positioning/subjects/t/thermodynamics/information-and-computation/)
