# Von Neumann — research for the rebuild of the person page

Research note, 2026-12-23, for `docs/positioning/persons/v/von-neumann.md`. Target: 900–1,400 words.

**Marks:** **[C]** checked in an opened source, named; "via" = quoted as given there, primary not opened. **[U]** unverified. **[S]** suggestion.

**Sources opened**
- **V1** *Theory of Self-Reproducing Automata* (1966). **V2** EDVAC report (1945), scan, archive.org/details/vnedvac.
- **V3** SEP: Kronz and Lupher, "Quantum theory and mathematical rigor". **V4** SEP: Myrvold. **V5** Taschetto and Correa da Silva, arXiv 2402.15031. **V6** Laudisa, arXiv 2405.08722.
- **V7** Mermin and Schack, arXiv 1805.10311. **V8** Bub, arXiv 1006.0499; Dieks, arXiv 1801.09305 (abstract and introduction). **V9** Petz, arXiv math-ph/0102013.
- **V10** Sakai 2021. **V11** Ferguson and Ferguson. **V12** Kuhn, introduction to the 2007 edition (publisher's sample). **V13** SEP: Ross, "Game theory".
- **V14** Backus 1978. **V15** Langton 1984. **V16** Sayama and Nehaniv, arXiv 2402.03961. **V17** MacTutor; Morgenstern's entry at encyclopedia.com.

---

## 1. Findings status

| Finding | State |
|---|---|
| Hidden-variables proof (queue l.497) | Wording now right (l.20); replies missing: §4 |
| Density matrix and entropy given to 1932 | Wrong: 1927, then the book |
| "founded game theory"; "is von Neumann's in origin" | Soften; forerunners named: §3 no. 4 |
| Measurement chain missing (Wigner's page needs it) | §3 no. 2 |
| "roughly 200,000 cells"; "completed" by Burks | Not found in V1; §3 no. 6 |
| Self-reproduction "not … biological … but a logical one" | Unsupported: §3 no. 6, §4 |
| "anticipated the discovery of DNA's role" (queue l.500) | Priority claim; cut |

## 2. Life

- Born in Budapest, 28 December 1903. Diploma in chemical engineering, Zurich, and doctorate in mathematics, Budapest, both 1926. [C, V17]
- Göttingen with David Hilbert, 1926–27; taught in Berlin and Hamburg to 1930. [C, V17]
- Princeton from 1930; one of the first six mathematics professors of the Institute for Advanced Study, 1933. [C, V17]
- Died in Washington, 8 February 1957. [C, V17]

External link: https://mathshistory.st-andrews.ac.uk/Biographies/Von_Neumann/

## 3. Key ideas

**1. One mathematics for quantum theory (1927, 1932).** Heisenberg's version used tables of numbers, Schrödinger's a wave. Von Neumann's papers of 1927 put both on one rigorous footing and proved them equivalent; the 1932 book sums this up. States live in an abstract space (Hilbert space); measurable quantities are operations on it. [C, V3]

**2. Where does the observer begin? (1932, ch. VI)** Left alone, a quantum state changes smoothly and predictably; at a measurement it jumps, with odds. [C, V4] *His example: reading a thermometer.* We may say "This is the temperature as measured by the thermometer". Or follow the mercury: "This length is seen by the observer". Or the light: "This image is registered by the retina of the observer". Or go on into the brain. "But in any case, no matter how far we proceed … at some point we must say: 'And this is perceived by the observer.' That is, we are obliged always to divide the world into two parts, the one being the observed system, the other the observer." "The boundary between the two is arbitrary to a very large extent." [C, via V5, Beyer translation, pp. 272–273] He then shows that the predictions are the same wherever the line is drawn. [C, V6]
- *Not his:* that consciousness makes the jump happen. Myrvold calls it "a persistent misconception"; "this is the opposite of his view". [C, V4] SEP's Copenhagen entry (Faye) reads him as needing the observer's mind. Say "often read as". Consciousness: on *Wigner*.

**3. Entropy for quantum states (1927).** *His example:* a gas of quantum systems in a box. Walls that let one state through and stop another can separate two states without work only if the states are fully distinct. The heat and work give a formula for the entropy of any mixture of states: zero when the state is fully known, larger the more mixed it is. [C, V9] "Von Neumann himself never made any connection between his quantum mechanical entropy and information." [C, V9]

**4. Games (1928; 1944, with Oskar Morgenstern).** What is the best plan when the result also depends on someone who is thinking about you?
- *Their example: Sherlock Holmes and Moriarty* (1944, pp. 175–178). Holmes's train leaves London for Dover; Moriarty can follow by special train. The one stop between is Canterbury. "Both opponents must choose the place of their detrainment in ignorance of the other's corresponding decision. If … they should find themselves, in fine, on the same platform, Sherlock Holmes may with certainty expect to be killed by Moriarty. If Sherlock Holmes reaches Dover unharmed he can make good his escape." [C, via V10] Any fixed plan can be guessed. The way out is chance, with the right odds: Moriarty should go to Dover with probability 60%, Holmes get off at Canterbury with 60%. [C, via Futility Closet, 28 February 2018; V10 confirms the 60%] Neither can then gain by outguessing.
- *The theorem (1928).* In every two-person game where one side's gain is the other's loss, such plans exist: the most one side can guarantee equals the least the other can hold it to (minimax). [C, V13]
- *Poker.* In his simplified model the best player bets on the best hands and bluffs with the **worst**, not the middling ones. [C, V11]
- *Forerunners.* Kuhn: "sporadic considerations by E. Zermelo, E. Borel, and H. Steinhaus". [C, V12] Link [Zermelo](/positioning/persons/z/zermelo/) for chess (1913).

**5. The program in the memory (1945).** The report on the EDVAC names five parts: arithmetic, control, memory, input, output (§2). For a machine "as nearly as possible all purpose", the instructions for one problem must be kept apart from the organs that carry out any instructions (§2.3). *His detail:* orders "come from M, i.e. from the same place where the numerical material is stored" (§14.1); each word in the memory starts with a mark, 0 for a number, 1 for an order (§15.1). A new task needs new contents, not new wiring. The machine should do one thing at a time, to keep it simple (§5.6). Its parts are compared with nerve cells that fire or do not, after McCulloch and Pitts (§4.2). [C, V2] Write "described", not "invented": it came out of a team's work. *The Computer and the Brain* (1958): content [U].

**6. A machine that makes itself (lectures 1948–49; manuscript 1952–53; published 1966).**
- *The puzzle.* A machine tool is more complicated than what it makes; living things make their like, and over time more complicated ones. His answer: complication "is degenerative below a certain minimum level"; above it automata can produce others "more complex and of higher potentialities" (pp. 79–80). [C, V1]
- *His picture.* An automaton floats among spare parts of a dozen or so kinds, picks them up and joins them (p. 75). Machine A builds whatever a coded chain describes. Machine B copies any chain. C runs them: B copies the chain, A builds from it, C ties the copy to the product. Given its own description, the whole makes another of itself, with a description. "This is not a vicious circle" (pp. 83–86). [C, V1]
- *The point.* The description is used twice: read as instructions, and copied unread. No part reproduces itself; together they do.
- *Change.* A random change in the description is passed on. In A, B or C it is mostly fatal; in an added part D it is inherited. "Self-reproduction includes the ability to undergo inheritable mutations as well as the ability to make another organism like the original" (p. 86). [C, V1]
- *The grid.* On a suggestion of Stanisław Ulam he moved it to a sheet of squares, each in one of 29 states and affected by its four neighbours. Burks, the editor: he "never completed the design of his cellular self-reproducing automaton; I indicate how to do this in Chapter 5". [C, V1]
- *His own limit.* By taking the parts as given "one has thrown half of the problem out the window, and it may be the more important half": how such parts are made of real things (p. 77). [C, V1]

**7. Other mathematics**, one sentence: ordinal numbers, axioms for sets, algebras of operators [C, V17].

## 4. Critics and replies

- **Grete Hermann (1935) and John Bell (1966), on hidden variables.** He argued that quantum theory "would have to be objectively false, in order that another description of the elementary processes than the statistical one be possible". The proof assumes that averages add even for quantities that cannot be measured together. Both objected: true of quantum averages, but no reason to ask it of the hidden states beneath. [C, V7; Bell's words in `bell-research.md` §3 no. 1] *Reply:* Jeffrey Bub (2010) and Dennis Dieks (2017): he never claimed to rule out every such theory, only those that keep the quantum way of representing quantities. [C, V8] N. David Mermin and Rüdiger Schack (2018) side with Hermann and Bell. [C, V7]
- **John Backus (1978), on the machine.** Between processor and memory runs "a connecting tube that can transmit a single word" at a time: "I propose to call this tube the von Neumann bottleneck". It is "an intellectual bottleneck that has kept us tied to word-at-a-time thinking". [C, V14, p. 615]
- **Christopher Langton (1984), on self-reproduction.** Asking for a machine that can build *anything* "has the unfortunate consequence that it eliminates all naturally occurring self-reproducing systems as well" (p. 137). His loop copies itself in a 10 by 15 patch, using its description in the same two ways. [C, V15] *Reply:* the loop meets Langton's criterion "but not von Neumann's", which asks for heritable change. [C, V16]

## 5. What other pages attribute to him

*Correct:* `born.md` l.38: the rigorous proof of equivalence is 1927, not 1932 [V3]. `persons/index.md` l.483: soften "founded".
*Hearsay, keep hedged:* `shannon.md` l.14, 38; `entropy/index.md` l.25 (naming entropy).
*Backed:* `bell.md` l.18–20, `wigner.md` l.12, 36, `time-evolution.md` l.18, `schelling.md` l.16, `langton.md` l.34. Seed and ring: none.

## 6. References, ready to paste

Keep as on the page: `bell-1966`, `nash-1950`, `von-neumann-1932`, `-1944`, `-1945`, `-1958`, `-1966`. Copy `langton-1984` (`langton.md`, name linked), `myrvold-2022` (`wigner.md`).

- <span id="backus-1978"></span>**[Backus, John](https://en.wikipedia.org/wiki/John_Backus)** (1978). [Can programming be liberated from the von Neumann style? A functional style and its algebra of programs](https://doi.org/10.1145/359576.359579). *Communications of the ACM* 21(8): 613–641.
- <span id="bub-2010"></span>**[Bub, Jeffrey](https://en.wikipedia.org/wiki/Jeffrey_Bub)** (2010). [Von Neumann's "no hidden variables" proof: a re-appraisal](https://doi.org/10.1007/s10701-010-9480-9). *Foundations of Physics* 40: 1333–1340.
- <span id="dieks-2017"></span>**Dieks, Dennis** (2017). [Von Neumann's impossibility proof: mathematics in the service of rhetorics](https://doi.org/10.1016/j.shpsb.2017.01.008). *Studies in History and Philosophy of Modern Physics* 60: 136–148.
- <span id="hermann-1935"></span>**[Hermann, Grete](https://en.wikipedia.org/wiki/Grete_Hermann)** (1935). Die naturphilosophischen Grundlagen der Quantenmechanik. *Abhandlungen der Fries'schen Schule* 6: 75–152. English: [Natural-philosophical foundations of quantum mechanics](https://doi.org/10.1007/978-94-024-0970-3_15), 2016.
- <span id="mermin-2018"></span>**[Mermin, N. David](https://en.wikipedia.org/wiki/N._David_Mermin)** and Rüdiger Schack (2018). [Homer nodded: von Neumann's surprising oversight](https://doi.org/10.1007/s10701-018-0197-5). *Foundations of Physics* 48(9): 1007–1020.
- <span id="petz-2001"></span>**Petz, Dénes** (2001). [Entropy, von Neumann and the von Neumann entropy](https://arxiv.org/abs/math-ph/0102013). arXiv.
- <span id="sakai-2021"></span>**Sakai, Yasuhiro** (2021). [Von Neumann, Morgenstern, and *Theory of Games*: critical reassessment of zero-sum games](https://shiga-u.repo.nii.ac.jp/record/14123/files/DPE14Sakai.pdf). Discussion Paper E-14, Shiga University.
- <span id="sayama-2024"></span>**Sayama, Hiroki** and Chrystopher L. Nehaniv (2024). [Self-reproduction and evolution in cellular automata: 25 years after Evoloops](https://doi.org/10.1162/artl_a_00451). *Artificial Life* 31: 81–95.
- <span id="von-neumann-1927"></span>**von Neumann, John** (1927). Thermodynamik quantenmechanischer Gesamtheiten. *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen* 1927: 273–291.
- <span id="von-neumann-1928"></span>**von Neumann, John** (1928). [Zur Theorie der Gesellschaftsspiele](https://doi.org/10.1007/BF01448847). *Mathematische Annalen* 100: 295–320.

## 7. Open checks and blocked sources

- Not opened: *Theory of Games*, the 1932 book, Hermann (via V5, V7, V10).
- Blocked: American Mathematical Society *Bulletin* 1958, National Academy memoir, Princeton's book page, ACM (Backus read in a university course copy).

## 8. Placement and discard

**Options.** (a) Full: thermometer, Holmes, program in memory, self-reproduction; the rest short. (b) Measurement chain here, consciousness on *Wigner*, the proof told on *Bell* with a pointer here. (c) See also: *Bell*, *Langton*, *Wigner*, *Zermelo*, beside *Complex Adaptive Systems*.

**Discard.** Childhood, bomb, death, EDVAC credit, Shannon anecdote, DNA, cell counts.
