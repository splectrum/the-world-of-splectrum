---
layout: default
lastmod: 2026-12-16
title: "Rolf Landauer (1927–1999)"
description: "Rolf Landauer, German-American physicist, held that information is physical and that erasing a bit has a minimum energy cost, Landauer's principle."
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Landauer

# Rolf Landauer (1927–1999)

Landauer argued that information is physical — that the erasure of information is a thermodynamic act with an irreducible energetic cost. His principle (1961): erasing one bit of information in a system at temperature T requires a minimum dissipation of k_B T ln 2 of energy, where k_B is [Boltzmann](/positioning/persons/b/boltzmann/)'s constant. The amount is small (at room temperature, about 3 × 10⁻²¹ joules per bit — far below what any current technology approaches), but the principle connects the abstract concept of information to the physical processes of [thermodynamics](/positioning/subjects/t/thermodynamics/). [Charles Bennett](/positioning/persons/b/bennett/) built on it what became the standard answer to [Maxwell](/positioning/persons/m/maxwell/)'s demon paradox, that erasing the demon's memory generates at least as much entropy as its sorting saves; John Earman and John Norton contest that answer. "Information is not a disembodied abstract entity; it is always tied to a physical representation", Landauer wrote in 1996.

---

## Life

Born 4 February 1927 in Stuttgart, Germany, into a Jewish family. Fled Nazi Germany with his parents in 1938, emigrating to the United States. Undergraduate at Harvard (BS, 1945). PhD in physics at Harvard (1950), studying semiconductor physics. Joined IBM's Thomas J. Watson Research Center in Yorktown Heights, New York (1952), where he spent his entire career — forty-seven years — rising to IBM Fellow (1969), the company's highest technical distinction.

IBM in the 1950s through 1990s was one of the world's leading centres for condensed-matter physics and computer science, and Landauer's position there gave him sustained access to both communities. His early work was on electron transport in disordered media — the Landauer formula for conductance (relating a wire's resistance to its quantum-mechanical transmission properties) is a foundational result in mesoscopic physics, distinct from his information-thermodynamics work but equally influential within condensed-matter physics.

Landauer was known for his insistence on physical concreteness — the repeated demand that abstract concepts be grounded in physical implementations. "Information is physical" was not just a result but a methodological stance: he was suspicious of theorising that floated free of material substrates. Died 27 April 1999 in Briarcliff Manor, New York.

---

## Landauer's principle and the thermodynamics of computation

"Irreversibility and Heat Generation in the Computing Process" (1961) is Landauer's central paper. The argument:

Computation involves logical operations. Some logical operations are logically irreversible — they lose information. An AND gate takes two input bits and produces one output bit; the output does not uniquely determine the inputs. The information about which specific input combination produced the output is erased.

Landauer argued that this logical irreversibility has a thermodynamic consequence: the erased information must be dissipated as heat. The minimum dissipation per bit erased is k_B T ln 2. He derived it from the connection between information and entropy: a bit of information corresponds to a factor of 2 in the number of microstates consistent with the macrostate; erasing it reduces the information-theoretic entropy of the computation and must therefore increase the thermodynamic entropy of the environment by at least the same amount.

The converse is also significant: logically reversible operations (operations that do not erase information) need not dissipate energy in principle. Bennett extended this in 1973, showing that any computation can be performed using only logically reversible operations (reversible computing), so that, on Landauer's principle, the thermodynamic cost of computation lies not in the computation itself but in the erasure — the act of clearing the tape, resetting the register, discarding intermediate results.

In quantum information theory, information is carried by quantum states whose properties (superposition, entanglement, no-cloning) have no classical analogue. Whether Landauer's classical analysis extends straightforwardly to quantum information processing, or whether the quantum case requires fundamentally different principles, has been explored by Bennett, [David Deutsch](/positioning/persons/d/deutsch/), and others, with results that are partly confirmatory and partly revisionary. The thermodynamics of quantum computation is an active field that builds on Landauer.

---

## Maxwell's demon

[Maxwell](/positioning/persons/m/maxwell/)'s demon (1867) appeared to violate the second law of thermodynamics: a being that could observe individual molecules and sort them by speed could reduce entropy without doing work. [Leo Szilard](https://en.wikipedia.org/wiki/Leo_Szilard) (1929) reformulated the problem in information-theoretic terms: the demon acquires information about each molecule, and this acquisition must have a thermodynamic cost. Landauer's 1961 paper is about computers and does not discuss the demon, though it remarks that the arguments for a cost of measurement "do not define measurement very well": "The mere fact that two physical systems are coupled does not in itself require dissipation." Bennett applied the principle to the demon in 1982, arguing that the critical step is not the acquisition of information but its erasure. The demon must eventually erase its memory (its storage is finite), and the erasure — by Landauer's principle — dissipates at least as much entropy as the demon's sorting saves. On this argument the second law is preserved.

Experimental confirmation of Landauer's principle came in 2012, when Antoine Bérut and colleagues measured the heat dissipated when a single bit of information was erased in a colloidal system, finding agreement with the Landauer bound. The result, they wrote, "demonstrates the intimate link between information theory and thermodynamics".

Experimental confirmation of the bound and the claim that the bound exorcises the demon are different claims, and the second is contested. John Earman and John Norton argued in "Exorcist XIV: The Wrath of Maxwell's Demon" (in two parts, 1998 and 1999) that Landauer's principle is neither necessary nor sufficient for the exorcism. Their charge is circularity in the standard derivations: the erasure cost is derived by assuming the second law holds, and the cost is then invoked to explain why the second law holds. Bennett replied in 2003, conceding a substantial part of the logical point while denying the conclusion.

---

## Key works

- Landauer, R., "Irreversibility and Heat Generation in the Computing Process," *IBM Journal of Research and Development* 5 (1961) — Landauer's principle; the thermodynamic cost of information erasure
- Landauer, R., "Information is Physical," *Physics Today* 44(5) (1991) — the programmatic statement; the methodological stance
- Landauer, R., "The Physical Nature of Information," *Physics Letters A* 217 (1996), 188–193 — the mature treatment; information as tied to physical representation (the "disembodied abstract entity" line is on p. 188)
- Landauer, R., "Spatial Variation of Currents and Fields Due to Localized Scatterers in Metallic Conduction," *IBM Journal of Research and Development* 1 (1957) — the Landauer formula for conductance (mesoscopic physics)

---

See also: [Information and Computation](/positioning/subjects/t/thermodynamics/information-and-computation/)
