# Bennett — checked material for the rework

**REWRITE**: the ideas are right, but they are told with technical detail and rankings, the Turing Award is missing, and logical depth is tied to the wrong paper.

2026-12-24. Checked in Bennett's reply of 2003 (B, arXiv:physics/0210005), IBM's page on him and its news release of March 2026 (IBM), the *Stanford Encyclopedia* on information processing and entropy (SEP), the abstract of 1995 on entanglement, and papers on logical depth. His papers of 1973, 1982, 1988 and 1993 were not opened.

## Life

Born New York City, 1943. Chemistry at Brandeis (degree 1964), doctorate at Harvard 1971 with David Turnbull and Berni Alder, on computer simulation of moving molecules. At Argonne near Chicago for a while; since 1972 (Wikipedia; IBM: 1973) at IBM Research in Yorktown Heights, where Landauer brought him. Still there in 2026. 2018 Wolf Prize; 2023 Breakthrough Prize, with Brassard, David Deutsch and Peter Shor; **2025 Turing Award with Gilles Brassard, announced 18 March 2026: NOT HELD.**

## Main ideas

- **Reversible computing** (landauer, information-and-computation, post 11-16). 1973. Landauer held that a computer must lose information in some steps. Bennett showed that every computation can be rearranged so that nothing is lost. The machine keeps the intermediate results, copies the answer, and then runs backwards until they are gone. Then nothing forces it to give off a least amount of heat, if it works slowly enough (B). Held. Bennett names Yves Lecerf as earlier; it "did not attract much attention" (B). So not *first*.
- **Maxwell's demon** (post 11-16; landauer, maxwell, information-and-computation, thermodynamics hub). 1982. The demon can look at a molecule without cost. But it must clear its memory before it starts again, and by Landauer's principle this costs at least as much as it has gained. So the second law holds. Before him most had put the cost in the looking (SEP). Held. **A similar argument was given by Oliver Penrose in 1970 (SEP): NOT HELD**, though information-and-computation tells it.
- **What Landauer's principle is worth** (landauer, information-and-computation). 2003. It is "in a sense" a restatement of the second law. Its use is to free people from the belief that every act of handling information must cost energy (B). Held.
- **Quantum cryptography, BB84** (field; deutsch). 1984, with Brassard. Two people make a secret key by sending single particles of light. Whoever listens in disturbs them, and this can be noticed. So a law of physics keeps the secret, not a sum that is hard to do. "The first practical quantum cryptography protocol" (IBM). The idea came from Stephen Wiesner's money that cannot be forged (thought out in 1968, printed 1983). First shown to work in 1989. Held, too long.
- **Quantum teleportation** (field; deutsch). 1993, with Brassard and four others. The exact state of a particle is carried over to another one far away. This needs a linked (*entangled*) pair and an ordinary message, and the first particle loses its state. So nothing goes faster than light. First done in experiments in 1997 (Wikipedia). Held.
- **Superdense coding** (field). 1992, with Wiesner: with an entangled pair, one particle can carry two bits (Wikipedia). NOT HELD; one sentence.
- **Entanglement distillation** (field). 1996. From many weakly entangled pairs one can make fewer strongly entangled ones, each side working only on its own particles (abstract). Held.
- **Logical depth** (kolmogorov). 1988. How long does it take to compute a thing from its shortest description? Something wholly regular takes little time, and so does something wholly random, since its shortest description is the thing itself. What takes long is *deep*. It measures organisation, where Kolmogorov complexity measures randomness. No fast process can make a deep thing from a shallow one (*slow growth law*). It cannot be computed in general (Doty and Moser 2007, arXiv:cs/0701123). Held, except the slow growth law and that it cannot be computed.

## Firm words

- "One of the founders" of quantum cryptography and quantum information: supported (IBM). "Became the standard answer": supported (SEP: "rapidly became accepted").
- "Remains the basis of commercial … systems", "central operation", "essential tool": no source; cut.

## Critics

**John Earman and John Norton** (1998–99): if the demon obeys the second law, the principle is not needed to save it; if it does not, the principle cannot save it. Bennett says they have a point, "with some justice" (B). Two sentences, as on Landauer's page, and point to information-and-computation.

## Present page

- `bennett-1988` is "Dissipation, information …", an essay in another book. Logical depth is defined in "Logical depth and physical complexity" (below).
- "A genome, a well-adapted organism, or a work of mathematics is deep": not found as Bennett's. Doty and Moser name a DNA sequence and a cell as complex; ice and gas as simple. Ascribe it or use these.
- "Whether depth captures what is distinctive … or whether the computational framing misses something …": page voice, no source. Cut.
- "Is computation then inherently irreversible …?": Landauer had answered yes.
- Quantum error correction and quantum complexity theory: named, never backed.
- "From the late 1970s": his first notes date from 1970 (IBM). Drop.

## References

Can go: `earman-1998`, `norton-2005`, `szilard-1929`, `wiesner-1983` if unnamed; `bennett-1988` as it stands. Add:

- <span id="bennett-1988"></span>**Bennett, Charles H.** (1988). Logical depth and physical complexity. In Rolf Herken (ed.), *The Universal Turing Machine: A Half-Century Survey*, 227–257. Oxford: Oxford University Press.
- <span id="doty-2007"></span>**Doty, David** and Philippe Moser (2007). [Feasible depth](https://arxiv.org/abs/cs/0701123). arXiv:cs/0701123.
- <span id="ibm-2026"></span>**IBM** (2026). [IBM Fellow and quantum pioneer Charles H. Bennett receives A.M. Turing Award](https://newsroom.ibm.com/2026-03-18-ibm-fellow-and-quantum-pioneer-charles-h-bennett-receives-a-m-turing-award-computings-highest-honor). Press release, 18 March 2026.

To `bennett-2003` add: ([preprint](https://arxiv.org/abs/physics/0210005)).

## Linking pages

No errors. The post of 11-16 agrees with the sources.
