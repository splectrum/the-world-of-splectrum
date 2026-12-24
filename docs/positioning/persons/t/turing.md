---
layout: default
lastmod: 2026-12-21
title: "Alan Turing (1912–1954)"
description: "Alan Turing, British mathematician, defined computability with the Turing machine and worked on codebreaking, the Turing test and morphogenesis."
summary: 'A mathematician whose 1936 paper defined the Turing machine, proved the halting problem undecidable and resolved the Entscheidungsproblem. He led the breaking of Enigma at Bletchley Park, proposed the imitation game (the Turing test) and a reaction-diffusion account of morphogenesis.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Turing

# Alan Turing (1912–1954)

Alan Turing, the mathematician of ["On Computable Numbers"](#turing-1936) (1936), was born on 23 June 1912 in Maida Vale, London. His father Julius was in the Indian Civil Service. He was educated at Sherborne School and King's College, Cambridge (BA in mathematics, 1934), became a Fellow of King's College (1935), and took his PhD at Princeton (1938), under [Alonzo Church](https://en.wikipedia.org/wiki/Alonzo_Church).

During the Second World War, Turing worked at the Government Code and Cypher School at [Bletchley Park](https://en.wikipedia.org/wiki/Bletchley_Park) (1939–45), where he led the effort to break the German Enigma cipher. His work — developing the Bombe (an electromechanical device for testing Enigma settings) and contributing to the breaking of the Naval Enigma — was central to the Allied signals-intelligence effort. The work was classified until the 1970s; Turing received no public recognition during his lifetime.

After the war, Turing joined the National Physical Laboratory (1945–48), where he designed the Automatic Computing Engine (ACE) — one of the first stored-programme computer designs. He was then reader in mathematics at the University of Manchester (1948–54), working on the Manchester Mark 1 computer and on the chemical basis of biological pattern formation (morphogenesis).

Turing was prosecuted for homosexuality in 1952 under British law — homosexual acts were criminal offences at the time. He was convicted of "gross indecency," accepted chemical castration as an alternative to imprisonment, and was stripped of his security clearance. He died on 7 June 1954 in Wilmslow, Cheshire, from cyanide poisoning. The inquest ruled suicide; the circumstances remain debated. He received a posthumous royal pardon (2013). The "Alan Turing law" (2017) retrospectively pardoned men convicted under the historical legislation.

---

## The Turing machine and computability

["On Computable Numbers, with an Application to the Entscheidungsproblem"](#turing-1936) (1936) is the founding paper of theoretical computer science. Turing defined a mathematical model of computation: a machine that reads and writes symbols on an infinite tape, one cell at a time, following a finite set of rules. The machine is specified entirely by its rule table — a finite description that determines what the machine does for every combination of current state and current symbol. Turing modelled it on a person computing: "We may compare a man in the process of computing a real number to a machine which is only capable of a finite number of conditions", the tape being "the analogue of paper". The name *Turing machine* is Church's, from [his 1937 review](#church-1937) of the paper.

**The universal Turing machine.** Turing showed that there exists a single machine — the universal Turing machine — that can simulate any other Turing machine. Given a description of any machine M and an input, the universal machine produces the same output as M would. The concept is the theoretical foundation of the stored-programme computer: a single device that can perform any computation, determined by its programme.

**The halting problem.** Turing proved that no algorithm can determine, for every possible programme and input, whether the programme will eventually halt or run forever. The proof is a diagonal argument (related to [Cantor](https://en.wikipedia.org/wiki/Georg_Cantor)'s and [Gödel](/positioning/persons/g/godel/)'s): assume such an algorithm exists, and derive a contradiction. The result establishes that there are limits to what computation can do — not practical limits (insufficient time or memory) but absolute limits (no procedure of any kind can solve the problem). It resolved [Hilbert](/positioning/persons/h/hilbert/)'s Entscheidungsproblem (decision problem) in the negative, independently of and simultaneously with [Church's proof](#church-1936b) using lambda calculus.

**The Church-Turing thesis.** The informal claim (not a theorem) that every effectively computable function is computable by a Turing machine. [Church](#church-1936a) (1936) proposed identifying the effectively calculable functions with the recursive, or lambda-definable, ones; the thesis identifies the formalisms as capturing the same intuitive notion of computability. It is widely accepted and has never been refuted, though it is not provable in the mathematical sense because "effectively computable" is an informal concept. In [Jack Copeland](#copeland-2023)'s [Stanford Encyclopedia entry](#copeland-2023) (2023), the thesis "is about computation as this term was used in 1936, viz. human computation": the "computers" of 1936 were people working by rule. [The entry](#copeland-2023) also gives the names' history: Kleene "seems to have been the first to use the word 'thesis'", calling it "Church's thesis" (1952) and "Church-Turing thesis" (1967); "Some prefer the name Turing-Church thesis". Robin Gandy (1980) set it apart from "Thesis M", that whatever a machine can calculate a Turing machine can, a separate claim. Quantum computing extends the range of practically feasible computation but does not extend the range of computability in the Church-Turing sense — a quantum computer can solve certain problems faster than a classical computer, but it cannot solve problems that a Turing machine cannot solve in principle.

---

## Artificial intelligence and morphogenesis

**["Computing Machinery and Intelligence"](#turing-1950)** (1950). The paper that introduced the question "Can machines think?" and proposed the imitation game (now called the Turing test) as a criterion: if a human interrogator, communicating by text with a machine and a human, cannot reliably distinguish between them, the machine should be credited with thinking. The test is behavioural — it asks not what the machine is doing internally but whether its external performance is indistinguishable from a human's. The paper anticipated and addressed multiple objections (the theological objection, the mathematical objection from Gödel, the argument from consciousness, Lady Lovelace's objection that machines cannot originate anything). It remains the most cited paper in the philosophy of artificial intelligence.

[Its last section](#turing-1950), "Learning Machines", proposes not programming an adult mind but building a "child machine" and educating it, with rewards and punishments. Turing compared the process to evolution — the structure of the child machine as hereditary material, its changes as mutation, the experimenter's judgement in place of natural selection — noting that "the survival of the fittest is a slow method for measuring advantages".

**["The Chemical Basis of Morphogenesis"](#turing-1952)** (1952). Turing's last major paper, published two years before his death, addresses a biological question: how does a homogeneous collection of cells develop into an organism with structured, non-homogeneous form — how do patterns arise in initially uniform tissue? Turing proposed a mechanism: reaction-diffusion systems, in which two or more chemical substances (morphogens) react with each other and diffuse through tissue at different rates. Under certain conditions, small random perturbations in the initial concentration are amplified by the reaction-diffusion dynamics, producing stable spatial patterns — stripes, spots, waves. The paper was largely ignored at publication; it has since been confirmed experimentally and is now recognised as a foundational contribution to mathematical biology and developmental biology. Modern developmental biology combines Turing-type mechanisms with genetic and mechanical processes.

---

## Where Turing stops

The Turing test has been criticised from multiple directions. [John Searle](#searle-1980)'s Chinese Room argument (1980) claims that passing the Turing test does not demonstrate understanding — a system can manipulate symbols according to rules without comprehending their meaning. [Ned Block](https://en.wikipedia.org/wiki/Ned_Block)'s Blockhead thought experiment argues that a sufficiently large lookup table could pass the test without any intelligence at all.

The Church-Turing thesis defines the boundary of the computable, but the boundary itself has been challenged. [Roger Penrose](/positioning/persons/p/penrose/) has argued that human mathematical understanding exceeds what any Turing machine can do — that the mind is non-computational (a claim disputed by, among others, the logician Solomon Feferman and the philosopher [David Chalmers](/positioning/persons/c/chalmers/)).

---

## References

- <span id="church-1936a"></span>**[Church, Alonzo](https://en.wikipedia.org/wiki/Alonzo_Church)** (1936a). [An unsolvable problem of elementary number theory](https://doi.org/10.2307/2371045). *American Journal of Mathematics* 58(2): 345–363.
- <span id="church-1936b"></span>**[Church, Alonzo](https://en.wikipedia.org/wiki/Alonzo_Church)** (1936b). [A note on the Entscheidungsproblem](https://doi.org/10.2307/2269326). *Journal of Symbolic Logic* 1(1): 40–41.
- <span id="church-1937"></span>**[Church, Alonzo](https://en.wikipedia.org/wiki/Alonzo_Church)** (1937). [Review of A. M. Turing, "On computable numbers, with an application to the Entscheidungsproblem"](https://doi.org/10.1017/S002248120003958X). *Journal of Symbolic Logic* 2(1): 42–43.
- <span id="copeland-2023"></span>**[Copeland, B. Jack](https://en.wikipedia.org/wiki/Jack_Copeland)** (2023). [The Church-Turing thesis](https://plato.stanford.edu/entries/church-turing/). *Stanford Encyclopedia of Philosophy* (first published 8 January 1997; substantive revision 18 December 2023).
- <span id="searle-1980"></span>**[Searle, John R.](/positioning/persons/s/searle/)** (1980). [Minds, brains, and programs](https://doi.org/10.1017/S0140525X00005756). *Behavioral and Brain Sciences* 3(3): 417–424.
- <span id="turing-1936"></span>**Turing, Alan M.** (1936). [On computable numbers, with an application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230). *Proceedings of the London Mathematical Society* s2-42(1): 230–265.
- <span id="turing-1950"></span>**Turing, Alan M.** (1950). [Computing machinery and intelligence](https://doi.org/10.1093/mind/LIX.236.433). *Mind* 59(236): 433–460.
- <span id="turing-1952"></span>**Turing, Alan M.** (1952). [The chemical basis of morphogenesis](https://doi.org/10.1098/rstb.1952.0012). *Philosophical Transactions of the Royal Society of London B* 237(641): 37–72.

---

See also: [Evolution](/positioning/subjects/e/evolution/) · [Evolutionary Computation](/positioning/subjects/e/evolution/evolutionary-computation/)
