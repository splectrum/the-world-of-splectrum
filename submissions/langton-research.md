# Langton — research for the rebuild of the person page

Research note, 2026-12-23, for `docs/positioning/persons/l/langton.md` (Christopher Langton). Target: life, then ideas tied to works, with named critics; body 900–1,400 words.

**Marks:** **[C]** checked against an opened source, named with the claim; "via" means quoted as that source gives it, the primary not opened. **[U]** unverified. **[S]** suggestion.

**Sources opened**
- **L1** Langton 1990, laboratory report LA-UR-90-379, full text at osti.gov. **L2** Langton, "A dynamical pattern", in Brockman, *The Third Culture* (1995), at edge.org. **L3** Edge biography.
- **L4** Kelly, *Out of Control* (1994), ch. 17, at kk.org: interviews with Langton.
- **L5** Wikiquote, "Christopher Langton", quoting the 1989 introduction with pages. **L6** Rennard, arXiv cs/0502060, quoting Langton 1986.
- **L7** Sayama and Nehaniv 2024, arXiv 2402.03961.
- **L8** Mitchell, Crutchfield and Hraber, "Dynamics, computation, and the 'edge of chaos'", arXiv adap-org/9306003. **L9** Mitchell, Hraber and Crutchfield 1993, arXiv adap-org/9303003.
- **L10** Boden, "Is metabolism necessary?", longer version, Sussex report CSRP 482.

---

## 1. Findings status

| Finding | State |
|---|---|
| Who coined "edge of chaos"; what the 1990 paper claims (N7) | Open. Resolved: §3 no. 5 |
| Critics unnamed (N7, P11, queue) | Open. Resolved: §4 |
| Ideas inside the life; note form; See also; no outside link (N27, N38–N41) | Open |
| "After military service" (new) | **Wrong**: conscientious objector, §2 |
| "The claim is not that digital organisms are alive" (new) | **Wrong**: §3 no. 3 |
| Edge of chaos as his alone; "maximum computational capacity" (new) | Packard missing; a conjecture, §3 no. 5 |

## 2. Life

- Born 1948. [U: Wikiquote; Wikipedia wavers between 1948 and 1949]
- A conscientious objector during the Vietnam War, he did alternative service at Massachusetts General Hospital, Boston, where he came to program its computers and met John Conway's Game of Life. [C, L4]
- University of Arizona; there he found the literature on cellular automata and John von Neumann's work. [C, L4]
- Doctorate, University of Michigan, 1991. [C, L8, which cites the thesis; the page says 1990, as does Langton's own paper] Under Arthur Burks. [U]
- Los Alamos National Laboratory, in the Complex Systems Group; then the Santa Fe Institute, directing its artificial-life program; editor of the journal *Artificial Life*. [C, L2, L3]
- Organised the first workshop on artificial life in 1987, and those of 1990 and 1992. [C, L3] Left research in the late 1990s. [U]

External link for the life: https://www.edge.org/memberbio/christopher_g_langton

## 3. Key ideas

**1. The process can move.** On the hospital job he had to run an old computer's programs on a new and different one. The way was to imitate the old machine in software. "This was a first-hand experience of moving a process from one medium to another. The hardware didn't matter. You could run it on any hardware. What mattered was capturing the essential processes." It made him wonder if life could move from carbon to silicon. [C, L4]

**2. The loop that copies itself (1984).**
- *Cellular automaton.* A grid of cells. Each is in one of a few states. At every tick each looks at its neighbours and changes by one fixed rule table, the same for all. [C, L1, simplified]
- *Before him.* Von Neumann had designed, on such a grid, a machine that copies itself: very large, because it could build anything. E. F. Codd made a simpler version. Langton dropped the demand to build anything, and kept only the copying. [C, L7]
- *The loop.* On screen it "looked like a small blue Q". Its description runs round inside it, "only 94 symbols" long. [C, L4] It puts out an arm, which turns corners until it closes into a second loop. [S: general description; the 1984 paper was not opened]
- *Instructions used twice.* The signals are carried out, to build the daughter, and copied unread, into the daughter. Langton made this the test of real self-reproduction, as against the mere spreading of a growing crystal. [C, L7] Von Neumann had seen that a self-copying machine must use its description in both ways; the cell was later found to treat DNA so. [C, L2]
- *What it lacks.* The copies are all alike, so the loops do not evolve. Hiroki Sayama's later "evoloops" do. [C, L7]

**3. Artificial life (1986–89).**
- *One example is not enough.* All life we know has one origin. It is "impossible to derive general principles from single examples". [C, via L5, 1989, p. 2] So make other examples: place "life-as-we-know-it within the larger picture of life-as-it-could-be". [C, via L5, 1989, p. 1] Study moves "from the analysis of 'what is' to the synthesis of 'what could be'". [C, L2]
- *Form, not stuff.* The field "views life as a property of the organization of matter, rather than a property of the matter which is so organized". [C, via L5, 1989, p. 2; also in L10] Its main assumption is that "the 'logical form' of an organism can be separated from its material basis of construction". [C, via L5, p. 11]
- *The strong claim is his own.* "We would like to build models that are so life-like that they cease to be models of life and become examples of life themselves." [C, via L6, 1986, p. 147; also in L10]
- *What is artificial.* Craig Reynolds's simulated birds follow a few rules about their neighbours, and flock. Langton: "The most important thing to remember about a-life is that the part that is artificial is not the life, but the materials. Real things happen. We observe real phenomena. It is real life in an artificial medium." [C, L4]

**4. From the bottom up (1995).** A fluid does not solve the equations that describe its flow. Its molecules collide, and the flow is what comes of it. In an ant colony "There's no one ant that's calling the shots". A pattern forms among the ants, and then takes hold of them. [C, L2] So, he says, "one can be both a vitalist and a mechanist at the same time": nothing is added to the parts, and yet the pattern is real and acts. [C, L2; gloss S]

**5. The edge of chaos (1990).**
- *The question.* When can a physical system, of itself, store, pass on and change information, as computing needs? [C, L1, simplified]
- *A dial.* Choose one cell state as "at rest". Langton's number λ (lambda) is the share of entries in the rule table that do *not* lead to rest. [C, L1] At zero everything goes quiet.
- *Turning it up.* First, activity dies at once. Then fixed or repeating patterns. Then, in a narrow zone, patterns that last very long, some standing still, some travelling. Beyond that, disorder. [C, L1]
- *Why the zone matters.* In the Game of Life small shapes called blinkers stay put and can serve as memory; gliders travel and can serve as signals. Too much order and nothing travels; too much disorder and nothing is kept. [C, L1; last sentence simplified]
- *The comparison.* It is like the passage "between the solid and fluid states of matter". Stephen Wolfram's four classes of automata find a place: two solid, one fluid, the fourth, the complex one, between. [C, L1]
- *The hypothesis.* "Computation may emerge spontaneously and come to dominate the dynamics of physical systems when those systems are at or near a transition between their solid and fluid phases." He calls it a conjecture. [C, L1]
- *Life.* Perhaps life began near such a transition, and had to steer between "too much order and too much chaos". [C, L1]
- *His own cautions.* The transition comes at different values in different runs; λ is "not necessarily the best parameter" and works poorly for small rule tables. [C, L1]
- *The name.* Norman Packard's "Adaptation toward the edge of chaos" came out in 1988, and Langton cites it. In Langton's paper the phrase stands in the title and the last paragraph; the working term is "phase transition". [C, L1] Say "with Norman Packard".

**Word test.** "Life-as-it-could-be", "λ parameter": his. "Edge of chaos": shared with Packard. "Strong" artificial life: others' term; here Boden's. [U]

## 4. Critics and replies

**1. Melanie Mitchell, James Crutchfield and Peter Hraber (1993): is computation found at the edge?** Packard had let rules evolve to do a task: tell whether more than half the cells start as 1. He reported that the good rules gathered at the edge of chaos. The three repeated it, and theirs gathered elsewhere, near λ = ½. The reason is simple: the task treats 0 and 1 alike, so a good rule must treat them alike too, and that alone puts it near ½. [C, L8, L9] Their results "do not disprove" the hypothesis, which they say has "not been rigorously formulated". [C, L8] Shows: the task decides which rules are good, not one number for the rule table.

**2. Margaret Boden (1999): is form enough?** A living body builds itself and keeps itself going, by taking in energy and budgeting it. That is metabolism, and it needs matter. A creature in a computer uses the mains; its "energy packets" are "pale simulations of the real thing". So "metabolism is necessary and strong A-Life is impossible". [C, L10]

**3. [Francisco Varela](/positioning/persons/v/varela/) (1995), in a sentence.** He disagreed with "his idea that the pattern is the thing": "there's an irreducible side to the situatedness of the organism and its history". [C, L2]

## 5. What other pages attribute

| Page | Says | Verdict |
|---|---|---|
| CAS, Key persons, l. 28 | "His contribution was the 'edge of chaos' concept" | Name Packard; artificial life is the larger contribution |
| CAS, Core concepts, l. 54 | "Langton argues" that computation and adaptation are richest there | Computation: backed, as conjecture. Adaptation: Packard's theme. No critic named |
| Life, Definitions, l. 44 | "As quoted on Wikiquote"; "took form furthest" | Wording found also in Boden: cite her instead; the second is a verdict |
| Kauffman l. 22; Solé l. 22; von Neumann l. 40; CAS Applications l. 28; persons index l. 278 | Pointers | Fine |
| Post 2026-11-08, l. 23 | The 1989 sentence | Backed via L5, L10 |

Seed and glossary: no mention.

## 6. References, ready to paste

Keep as printed: `langton-1984`, `langton-1986`, `langton-1989`, `wolfram-1984`. To `langton-1990` add: `[Open copy](https://www.osti.gov/servlets/purl/7264125).` Add:

- <span id="boden-1999"></span>**[Boden, Margaret A.](https://en.wikipedia.org/wiki/Margaret_Boden)** (1999). [Is metabolism necessary?](https://doi.org/10.1093/bjps/50.2.231) *British Journal for the Philosophy of Science* 50(2): 231–248.
- <span id="kelly-1994"></span>**[Kelly, Kevin](https://en.wikipedia.org/wiki/Kevin_Kelly_%28editor%29)** (1994). [*Out of Control*](https://kk.org/mt-files/outofcontrol/ch17-f.html), ch. 17. Reading, MA: Addison-Wesley.
- <span id="langton-1995"></span>**Langton, Christopher G.** (1995). [A dynamical pattern](https://edge.org/node/21010). In John Brockman, *The Third Culture: Beyond the Scientific Revolution*. New York: Simon & Schuster.
- <span id="mitchell-1993c"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)**, [James P. Crutchfield](https://en.wikipedia.org/wiki/James_P._Crutchfield) and Peter T. Hraber (1993). [Dynamics, computation, and the "edge of chaos": a re-examination](https://arxiv.org/abs/adap-org/9306003). arXiv: adap-org/9306003.
- <span id="packard-1988"></span>**[Packard, Norman H.](https://en.wikipedia.org/wiki/Norman_Packard)** (1988). Adaptation toward the edge of chaos. In J. A. S. Kelso, A. J. Mandell and M. F. Shlesinger (eds), *Dynamic Patterns in Complex Systems*, 293–301. Singapore: World Scientific.
- <span id="sayama-2024"></span>**Sayama, Hiroki** and Chrystopher L. Nehaniv (2024). [Self-reproduction and evolution in cellular automata: 25 years after evoloops](https://arxiv.org/abs/2402.03961). *Artificial Life* 31(1): 81–95.

## 7. Open checks and blocked sources

- Birth year; Burks as supervisor; when he left research; Kelly's publisher.
- Blocked: the 1984 and 1986 papers and the thesis. The 1989 introduction was not found in an authorised copy; its lines stand on Wikiquote, one also on Boden.
- Boden is quoted from the report version, not the journal's.

## 8. Placement and discard

- **Order [S]:** the process can move; the loop; artificial life; bottom up, short; edge of chaos; critics.
- **Pointers [S]:** [Bak](/positioning/persons/b/bak/), whose systems tune themselves where Langton's dial is turned by hand; [Kauffman](/positioning/persons/k/kauffman/); [Bedau](/positioning/persons/b/bedau/); in See also, [Life: definitions](/positioning/subjects/l/life/definitions/).
- **Discard:** the hang-gliding accident (private); workshop guests; Wolfram's classes in detail.
