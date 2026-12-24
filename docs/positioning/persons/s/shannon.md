---
layout: default
lastmod: 2026-12-20
title: "Claude Shannon (1916–2001)"
description: "Claude Shannon, founder of information theory: the bit, channel capacity, the mathematical theory of communication, and its shared form with entropy."
summary: 'A mathematician and electrical engineer at Bell Labs and MIT. His master''s thesis (1937) applied Boolean algebra to switching circuits; "A Mathematical Theory of Communication" (1948) founded information theory, with the bit, information entropy, channel capacity and the source coding theorem.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Shannon

# Claude Shannon (1916–2001)

Claude Shannon, the mathematician and electrical engineer who founded information theory, was born on 30 April 1916 in Petoskey, Michigan. He grew up in Gaylord, Michigan. He earned a BS in mathematics and electrical engineering from the University of Michigan (1936). He moved to MIT, where his master's thesis (1937) — ["A Symbolic Analysis of Relay and Switching Circuits"](#shannon-1938) — demonstrated that Boolean algebra could be used to analyse and design electrical circuits. The thesis is widely regarded as the founding document of digital circuit design: it showed that the logic of switches (on/off, true/false) maps directly onto the algebra of propositions, making it possible to design circuits that perform logical operations.

He earned a PhD from MIT (1940), with a thesis on "An Algebra for Theoretical Genetics" — Boolean methods applied to Mendelian inheritance, a cross-domain move that foreshadowed the information theory work. He spent a year at the Institute for Advanced Study in Princeton (1940–41), where he overlapped with [von Neumann](/positioning/persons/v/von-neumann/). He worked at Bell Telephone Laboratories from 1941, where the information theory work was done. The wartime context — communication, cryptography, signal processing — shaped the problems. He also worked on fire-control systems and cryptography during the war; his classified report "A Mathematical Theory of Cryptography" (1945) paralleled the information theory work (the declassified version appeared as ["Communication Theory of Secrecy Systems,"](#shannon-1949a) 1949).

He was appointed professor at MIT (1956), where he remained until retirement. Shannon was famously playful — he built juggling machines, a flame-throwing trumpet, a mechanical mouse that could learn to navigate a maze (Theseus, 1950), and various other gadgets. He was awarded the National Medal of Science (1966), the Kyoto Prize (1985), and the IEEE Medal of Honor. He was diagnosed with Alzheimer's disease in the early 1990s. He died on 24 February 2001 in Medford, Massachusetts, aged eighty-four.

---

## A Mathematical Theory of Communication

Published in two parts in the *Bell System Technical Journal* (July and October 1948). Republished as a book with [Warren Weaver](#weaver-1949)'s expository essay ([*The Mathematical Theory of Communication*](#shannon-1949b), University of Illinois Press, 1949). The paper declares communication theory "heavily indebted" to [Norbert Wiener](/positioning/persons/w/wiener/), whose wartime report on prediction and filtering gave "the first clear-cut formulation of communication theory as a statistical problem" ([Part III, note 4](#shannon-1948)).

From the introduction of the [1948 paper](#shannon-1948): "The fundamental problem of communication is that of reproducing at one point either exactly or approximately a message selected at another point. Frequently the messages have meaning; that is they refer to or are correlated according to some system with certain physical or conceptual entities. These semantic aspects of communication are irrelevant to the engineering problem. The significant aspect is that the actual message is one selected from a set of possible messages." The theory measures how much information a message carries, not what it means.

[Warren Weaver](#weaver-1949)'s essay in the 1949 book names three levels of the problem of communication: "How accurately can the symbols of communication be transmitted? (The technical problem.)"; "How precisely do the transmitted symbols convey the desired meaning? (The semantic problem.)"; "How effectively does the received meaning affect conduct in the desired way? (The effectiveness problem.)" The theory addresses the first; Weaver wrote that "information must not be confused with meaning", but that "this does not mean that the engineering aspects are necessarily irrelevant to the semantic aspects" (*The Mathematical Theory of Communication*, 1964 printing, pp. 4, 8). He imagined a "Semantic Receiver" after the engineering receiver, subjecting the message "to a second decoding", and a further box for "semantic noise" between the source and the transmitter (p. 26). The schematic of the 1948 paper runs from an information source through a transmitter, a channel subject to noise and a receiver to a destination.

**The source coding theorem.** The amount of information produced by a source can be quantified by its [entropy](/positioning/subjects/e/entropy/): H = −Σ p_i log p_i, where p_i is the probability of the i-th message. A source that produces equiprobable messages has maximum entropy (maximum uncertainty, maximum information per message). A source whose output is perfectly predictable has zero entropy (no uncertainty, no information). Shannon adopted John Tukey's term **bit** (binary digit) as the fundamental unit of information — the amount of information gained by learning the outcome of a fair coin flip.

**The channel capacity theorem.** Every communication channel has a maximum rate at which information can be transmitted reliably — the channel capacity. Shannon proved that it is possible to transmit information at any rate below the channel capacity with an arbitrarily low probability of error, by using sufficiently sophisticated encoding. The theorem is an existence proof: it demonstrates that reliable communication is possible but does not specify how to build the codes. The construction of codes approaching the Shannon limit became a major research programme — turbo codes (1993) and low-density parity-check codes eventually came close.

**Noise and redundancy.** The theory treats noise as a mathematical quantity — the conditional entropy of the received signal given the sent signal — and redundancy as the difference between a source's maximum possible entropy and its actual entropy. Natural language, for example, is highly redundant: English has roughly 50% redundancy, meaning that about half of what is written is predictable from context. The redundancy provides error correction — we can read text with missing letters because the structure of the language constrains the possibilities. ["Prediction and entropy of printed English"](#shannon-1951) (1951) treats the redundancy of natural language.

---

## The entropy connection

Shannon's information entropy has the same mathematical form as [Gibbs](/positioning/persons/g/gibbs/)'s thermodynamic entropy. The comparison is told under [What entropy is](/positioning/subjects/t/thermodynamics/what-entropy-is/). Shannon did not claim that information *is* entropy in a physical sense. The connection was noted immediately. A well-known story has von Neumann advising Shannon to call his measure "entropy" because "nobody knows what entropy really is, so in a debate you will always have the advantage" — recorded by [Tribus and McIrvine](#tribus-1971) in 1971. When Robert Price asked him about it in 1982, Shannon did not think that it had been so. Price pointed out that Shannon's classified cryptography report of 1945 already used the word.

Whether the connection is merely formal (the same mathematics applied to different domains) or physically substantive (information and thermodynamic entropy are the same thing measured differently) has been debated since. [Rolf Landauer](#landauer-1961) argued that it is physical: his principle (1961) holds that erasing one bit of information requires a minimum dissipation of k_B T ln 2 of energy. [Charles Bennett](/positioning/persons/b/bennett/)'s work on reversible computation and Maxwell's demon further developed the information-thermodynamics interface. The connection is now a working framework in statistical mechanics, quantum information theory, and the physics of computation — though the underlying question of whether the two entropies are one quantity remains open in the foundations literature, where [the reading of entropy](/positioning/subjects/t/thermodynamics/what-entropy-is/) is itself disputed.

---

## The master's thesis

["A Symbolic Analysis of Relay and Switching Circuits"](#shannon-1938) (1937). The thesis demonstrated that the design of switching circuits (telephone exchanges, computing circuits) could be systematised using Boolean algebra. Every relay circuit can be described as a Boolean function; every Boolean function can be implemented as a relay circuit. The thesis provided the theoretical foundation for digital circuit design. Howard Gardner later called it "possibly the most important, and also the most noted, master's thesis of the century."

---

## References

- <span id="landauer-1961"></span>**[Landauer, Rolf](/positioning/persons/l/landauer/)** (1961). [Irreversibility and heat generation in the computing process](https://doi.org/10.1147/rd.53.0183). *IBM Journal of Research and Development* 5(3): 183–191.
- <span id="shannon-1938"></span>**Shannon, Claude E.** (1938). [A symbolic analysis of relay and switching circuits](https://doi.org/10.1109/T-AIEE.1938.5057767). *Transactions of the American Institute of Electrical Engineers* 57(12): 713–723.
- <span id="shannon-1948"></span>**Shannon, Claude E.** (1948). [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal* 27(3): 379–423 (July) and [27(4): 623–656](https://doi.org/10.1002/j.1538-7305.1948.tb00917.x) (October).
- <span id="shannon-1949a"></span>**Shannon, Claude E.** (1949). [Communication theory of secrecy systems](https://doi.org/10.1002/j.1538-7305.1949.tb00928.x). *Bell System Technical Journal* 28(4): 656–715.
- <span id="shannon-1949b"></span>**Shannon, Claude E.** and [Warren Weaver](https://en.wikipedia.org/wiki/Warren_Weaver) (1949). *The Mathematical Theory of Communication*. Urbana: University of Illinois Press.
- <span id="shannon-1951"></span>**Shannon, Claude E.** (1951). [Prediction and entropy of printed English](https://doi.org/10.1002/j.1538-7305.1951.tb01366.x). *Bell System Technical Journal* 30(1): 50–64.
- <span id="tribus-1971"></span>**[Tribus, Myron](https://en.wikipedia.org/wiki/Myron_Tribus)** and Edward C. McIrvine (1971). [Energy and information](https://doi.org/10.1038/scientificamerican0971-179). *Scientific American* 225(3): 179–188.
- <span id="weaver-1949"></span>**[Weaver, Warren](https://en.wikipedia.org/wiki/Warren_Weaver)** (1949). [Recent contributions to the mathematical theory of communication](https://archive.org/details/mathematicaltheo00shan). In Claude E. Shannon and Warren Weaver, *The Mathematical Theory of Communication*. Urbana: University of Illinois Press.

---

See also: [Thermodynamics](/positioning/subjects/t/thermodynamics/) · [Complex Adaptive Systems](/positioning/subjects/c/complex-adaptive-systems/)
