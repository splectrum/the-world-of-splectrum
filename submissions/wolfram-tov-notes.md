# Wolfram — checked material for the rework

2026-12-24. The page is Stephen Wolfram (born 1959), physicist and computer scientist, living. Checked at the source named unless marked UNCHECKED. **W84**, **W85**, **W20** = `wolfram-1984`, `wolfram-1985`, `wolfram-2020b`; **NKS** = `wolfram-2002`; **CA** = "Cellular automata" (*Stanford Encyclopedia*). The note `git show f8b77218:submissions/wolfram-research.md` stands (NKS quotations were checked there).

## Inbound: what linking pages rely on

- `adjacent-traditions`: he looked at the simplest rules there are and found one whose pattern looks like chance. **Held** (rule 30), without the general point as heading.
- `the-paradigm-cases`: the link text is *cellular automata*, for Crutchfield's intrinsic emergence. **Held**, in italics after a description; give the definition first, in bold.
- `langton`: the four classes (1984): uniform; repeating; chaotic; and a fourth with long-lived moving figures. **Held**, unnumbered; number them. Langton's λ places the fourth between order and chaos.
- `von-neumann`: he took up cellular automata when they became a field. **Held.** CA: his papers of the 1980s helped put a growing community "on the scientific map".
- `zenil`: edited a volume on *A New Kind of Science* (2013). The book is **held**.
- His own summary promises *simple programs* and the *Wolfram Physics Project*; the body has neither name.

## Names to restore

- **Cellular automaton**: a grid or row of cells, each of which changes step by step by one rule that looks at its neighbours.
- **Elementary cellular automata**: a row, two colours, nearest neighbours: 256 rules. The numbering, as in *rule 30*, is his (1983; CA).
- **Simple programs**: his name for systems with very simple rules (NKS, ch. 3). Claim: simple rules from a simple start can give behaviour as complicated as anything in nature, and nature mostly works so. The second half is his view, not a finding.
- **The four classes; class 4** (W84). CA calls this "the first qualitative taxonomy" of their behaviour. He sorted them by eye.
- **Universal computation (Turing-complete)**: able to compute whatever any computer can. W84 offers it as a "speculation" for class 4.
- **Rule 110.** Conjectured universal by Wolfram in 1985, proved by Matthew Cook while assisting him, published 2004 (Cook's abstract).
- **Computational irreducibility** (W85): for some systems no short cut exists; one finds what they do only by "direct simulation or observation". It holds for systems that can act as a universal computer. That it is common in physics is what the paper "suggests".
- **Principle of Computational Equivalence** (NKS, ch. 12): almost all processes that are not obviously simple are equally powerful as computations. A hypothesis, in his own words "bold".
- **Wolfram Physics Project** (2020). The universe as a **hypergraph**: points joined by relations, where one relation may join more than two points. A rule replaces small pieces by others, again and again. Space is the large-scale structure of the hypergraph; time is "the progressive application of rules".
- **Multiway graph**: the graph of everything that can happen when the rule may be applied in different places. From it he wants to get quantum mechanics.
- **Causal invariance**: the order of application makes no difference to which events cause which. From it he derives special relativity. Its most common name, he says, is *confluence*. "We don't (yet) know an actual rule that represents our universe."

## Critics

- **Weinberg** (2002) aims at NKS: no complicated thing in the real world explained; the principle too vague to be proved.
- **Israeli and Goldenfeld** (2004) aim at what irreducibility means for physics: at a coarser scale even such systems can often be predicted.
- **Harlow, Aaronson** with Gorard's reply (Becker 2020) aim at the Physics Project: one sentence for all three.

## Present statements to correct

- "Of the fourth kind he supposed that it can compute whatever can be computed at all. For one of these rules, number 110 …" reads as if the guess of 1984 covered rule 110. W84 (section 8) says the opposite of the elementary rules: they "are too simple to support universal computation". The conjecture on rule 110 is of 1985. Give both dates.
- "The order does not matter": say what does not depend on it (above).
- The project site can come back: [The Wolfram Physics Project](https://www.wolframphysics.org/) (opened).

## References to add

- <span id="berto-2023"></span>**Berto, Francesco** and Jacopo Tagliabue (2023). [Cellular automata](https://plato.stanford.edu/entries/cellular-automata/). *Stanford Encyclopedia of Philosophy* (first published 26 March 2012; substantive revision 15 December 2023). (Also in `persons/v/von-neumann.md`, without the revision date.)
- <span id="wolfram-1983"></span>**Wolfram, Stephen** (1983). [Statistical mechanics of cellular automata](https://doi.org/10.1103/RevModPhys.55.601). *Reviews of Modern Physics* 55(3): 601–644. (Crossref data; text UNCHECKED.)

## Linking pages

- `adjacent-traditions`: "Take a sheet of squares", then "the simplest rules there are". His simplest rules, rule 30 among them, run on a single *row* of cells, not a sheet. Add "on a single row".
