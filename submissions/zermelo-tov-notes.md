# Zermelo — checked material for the rework

2026-12-24. Checked at the source named unless marked UNCHECKED. **H** = `hallett-2013`; **AC** = `bell-jl-2021`; **ST** = `bagaria-2023`; **U** = `uffink-2007`; **Z1**, **Z2** = `zermelo-1896`, `-1896b` (scans). Older findings: `zermelo-research.md`; what is checked there stands.

## What linking pages rely on

- the-laws-and-the-reduction, the-arrow-of-time (seed), boltzmann, poincare: the recurrence objection, about entropy in a bounded system. **Told as a story; the names, "entropy" and "second law" are missing.**
- boltzmann: his reply (the time is too long to matter). Held.
- planck: assistant in Berlin. Held.
- von-neumann: something related for chess. Held.
- godel: Zermelo–Fraenkel set theory; the axiom of choice consistent with it. **Name missing.**
- poincare: discussion with Poincaré, Russell and Peano on sets. Held in part (the wall).

## Names to restore

- **Poincaré recurrence theorem** (1890). A mechanical system confined to a bounded region returns, from almost every starting state, as near as one likes to that state, again and again.
- **Recurrence objection** (1896). So no quantity that depends only on the mechanical state, entropy included, can rise for ever. Either the second law or the mechanical theory of heat must be changed in principle (Z1, p. 493).
  - *Target:* every mechanical derivation of the second law, and Maxwell and Boltzmann's claim that a gas must settle into their distribution (Z1, p. 494). Not the H-theorem by name: he puts off examining Boltzmann's proofs, and says later that he came to know that work only afterwards (Z2, p. 793). The second paper does discuss the H-curve.
  - *Not the first:* Poincaré drew a similar conclusion in 1893; it seems not to have been noticed in Germany. Zermelo's argument, unlike his, does not rest on experience (U, § 4.5).
- **H-theorem.** Boltzmann's proof (1872) that a quantity H can only fall as a gas approaches equilibrium. He answered Zermelo that it holds with overwhelming probability, not without exception.
- **Well-ordering theorem** (1904). Every set can be ordered so that each non-empty part has a first member. Cantor had assumed it (1883, "a law of thought"); Zermelo proved it.
- **Axiom of choice.** For any collection of non-empty sets there is a set, or function, that takes one member from each. In 1904 a "logical principle", in 1908 an axiom (H). AC: he "formulated" it in 1904. Do not say he was the first to use it: he says himself that it is applied everywhere. It is equivalent to the well-ordering theorem.
- **Russell's paradox.** Zermelo found it independently, some time between 1897 and 1902; whether before Russell is not settled (Stanford Encyclopedia, "Russell's paradox").
- **Axiomatic set theory** (1908). The first axiomatisation (H, ST). Seven axioms.
- **Axiom of separation.** A property picks out members of a set already given; it makes no set by itself. That blocks Russell's paradox.
- **Zermelo–Fraenkel set theory (ZF; with choice, ZFC).** Fraenkel and Skolem added the axiom of *replacement* and stated separation precisely; von Neumann added *foundation* (ST). ZFC is the standard axiom system.
- **Banach–Tarski paradox** (1924). With choice, a ball can be split into finitely many pieces that make two balls of the same size.
- **Independence of choice.** Gödel (1938): no contradiction comes from adding it. Cohen (1963): it does not follow from the other axioms.
- **Constructivist objection.** Borel, Baire and Lebesgue accepted only objects that can be defined (AC). Brouwer rejected arbitrary infinite subsets (Stanford Encyclopedia, "Early development"). **Do not write that constructivists reject the axiom:** Bishop and Martin-Löf accept it, read constructively (AC).
- **Zermelo's theorem** (1913). In chess either White can force a win, or Black can, or both can force at least a draw. "Generally agreed" to be the first formal theorem of game theory. He did not use backward induction, as is often said (`schwalbe-2001`).

## Present statements to correct

- "Zermelo saw what this means": add Poincaré 1893, or leave the order open.
- "Skolem said it exactly": Weyl had proposed the same in 1910 (H).
- "With a few additions": name them.
- `hallett-2013`: add "(first published 2 July 2013)".

## References to add

- <span id="bagaria-2023"></span>**Bagaria, Joan** (2023). [Set theory](https://plato.stanford.edu/entries/set-theory/). *Stanford Encyclopedia of Philosophy* (first published 8 October 2014; substantive revision 31 January 2023).
- <span id="bell-jl-2021"></span>**Bell, John L.** (2021). [The axiom of choice](https://plato.stanford.edu/entries/axiom-choice/). *Stanford Encyclopedia of Philosophy* (first published 8 January 2008; substantive revision 10 December 2021). *(Not John S. Bell.)*
- <span id="uffink-2007"></span>**Uffink, Jos** (2007). [Compendium of the foundations of classical statistical physics](https://philsci-archive.pitt.edu/2691/). *(PDF there read; the printed volume UNCHECKED.)*
- Copy `poincare-1890` from `persons/p/poincare.md`.

## Linking pages

- **poincare**: "the objection later drawn from it is told under Zermelo and Boltzmann". Poincaré drew it himself in 1893 (U).
- **the-arrow-of-time** (seed, author's text): "must eventually return" leaves out the rare exceptions. Minor.
