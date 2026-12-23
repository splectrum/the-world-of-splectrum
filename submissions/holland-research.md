# Holland — research for the rebuild of the person page

Research note, 2026-12-23, for `docs/positioning/persons/h/holland.md`. Body of the page: 900–1,400 words.

**Marks:** **[C]** checked against an opened source, named by key; "via" means quoted as that source gives it. **[U]** unverified. **[S]** suggestion.

**Sources opened**
- **H1** Santa Fe Institute memorial, https://www.santafe.edu/news/item/in-memoriam-john-holland/. The biography link. **H2** MacArthur Foundation, https://www.macfound.org/fellows/class-of-1992/john-h-holland.
- **H3** Forrest and Mitchell, "Adaptive computation: the multidisciplinary legacy of John H. Holland" (2016), authors' copy, https://www.cs.unm.edu/~forrest/publications/jhh-cacm-2016.pdf.
- **H4** Holland, "Genetic algorithms", *Scientific American* (1992), https://www.cc.gatech.edu/~turk/bio_sim/articles/genetic_algorithm.pdf.
- **H5** Holland, "Genetic algorithms", *Scholarpedia* (2012), http://www.scholarpedia.org/article/Genetic_algorithms.
- **H6** Holland, questions and answers on emergence, NOVA (2007), https://www.pbs.org/wgbh/nova/article/holland-emergence.
- **H7** Review of *Emergence*, *JASSS* 1(4) (1998), https://www.jasss.org/1/4/review1.html. Quotes the book with pages.
- **H8** Shalizi, review of *Emergence* (1998), https://bactra.org/reviews/holland-on-emergence/. **H9** His review of *Induction*, https://bactra.org/reviews/hhnt-induction/.
- **H10** Mitchell, Holland and Forrest, "When will a genetic algorithm outperform hill climbing?" (1993), https://proceedings.neurips.cc/paper/1993/file/ab88b15733f543179858600245108dd8-Paper.pdf.
- **H11** Smith and Bedau, "Is Echo a complex adaptive system?" (2000), https://people.reed.edu/~mab/publications/papers/smith.pdf. Summarises *Hidden Order* with pages.
- **H12** Gell-Mann, "What is complexity?" (1995), https://complexity.martinsewell.com/Gell95.pdf.

---

## 1. Findings status

From the site review of 2026-12-24 and the queue (P15; l.200, 348, 509); nothing in `scheduled-tasks.md`.

| Finding | State |
|---|---|
| "treated the irreducibility of the macro to the micro as a feature" (P15) | **Wrong against the sources.** He links emergence to reduction. §3 no. 7 |
| "almost by definition, parsing-resistant", given to *Emergence* (queue) | Not found in any opened source or search. **Cut**, also on CAS *Core concepts* |
| "An agent interacting with its environment generates internal models…" (queue) | Not found. **Cut**, also on CAS |
| Schema theorem and building blocks without a critic (N36) | §4: Holland himself is a co-author of the test |
| *Induction* and the bucket brigade missing (N29) | §3 no. 5 |
| Page verdicts, "thread", "more suggestive than settled" (N31, N34) | Cut; Shalizi says it with reasons |
| Biography link, fragments, rules (N45, N46) | Open. H1 |
| N6, N10 | Done |

## 2. Life

- Born 2 February 1929 in Fort Wayne, Indiana. [U: Wikipedia only]
- MIT, BS 1950; University of Michigan, MA 1954 and PhD 1959. [C, H2] The doctorate was "arguably one of the world's first computer science Ph.D. degrees". [C, H3] Under Arthur Burks. [U: Wikipedia only]
- At IBM in the 1950s he helped simulate Donald Hebb's theory of how groups of nerve cells learn. [C, H1]
- On the Michigan faculty for more than fifty years, as professor of psychology and of computer science and engineering. [C, H1, H2]
- External professor at the Santa Fe Institute, where he began the programme in adaptive computation. MacArthur Fellow 1992. [C, H1, H2]
- Died 9 August 2015 in Ann Arbor. [C, H1]

## 3. Key ideas

**1. Adaptation, not equilibrium.** He wanted one theory of how systems of many kinds adapt: species, immune systems, minds, economies. For Holland "a system in stable equilibrium is essentially dead". [C, H3, the authors' words for his view]

**2. The genetic algorithm (from the 1960s; *Adaptation in Natural and Artificial Systems*, 1975).**
- Write each trial solution as a string of 1s and 0s. Rate every string. The better ones mate: two strings are cut at the same random point and swap tails (crossover). Rarely, a single symbol flips (mutation). [C, H4]
- **Why mating matters:** earlier attempts leaned on mutation. "Mutation alone does not generally advance the search for a solution, but it does provide insurance against the development of a uniform population incapable of further evolution." [C, H4]
- **Example:** designing a jet-engine turbine, with over a hundred variables. An engineer took eight weeks to a satisfactory design; an expert system took less than a day and found twice the improvement; with a genetic algorithm added, two days gave three times the engineer's improvement. [C, H4]

**3. Building blocks.** He puts it as a puzzle. An outstanding parent, "say, an 'Einstein'", never comes back in the next generation, because mating breaks up its string. So: "What is passed from generation to generation if the parents' specific chromosomes are never passed on?" [C, H5]
- **His answer:** short clusters of symbols, "schemas". With * for "anything", the string 11011001 belongs to 11******, to 1******1 and to many more. Clusters found in better-than-average strings spread; short ones are rarely cut by crossover. They become building blocks for later strings. [C, H4, H5] That is the **schema theorem** in words. [S]
- Rating a few thousand strings therefore samples a far larger number of such regions at once. "This implicit parallelism gives the genetic algorithm its central advantage over other problem-solving processes." [C, H4]

**4. Exploring and exploiting.** A chess player who has a good line can go on using it, or try something new and risk losing. Using only what works "makes the discovery of truly novel strategies unlikely". Any adapting system must balance the two. [C, H4; H3 for the general point]

**5. Rules that compete, and internal models (classifier systems; *Induction*, 1986, with Keith Holyoak, Richard Nisbett and Paul Thagard).**
- **Example:** rules for telling a dog. "Hairy", "slobbers", "barks", "loyal" and "chases sticks" speak for it; "metallic", "speaks Urdu" and "possesses credit cards" speak against. Each rule is a hypothesis about the world. [C, H4]
- Rules need not agree. They compete, and those that lead to success gain strength. "Competition among rules provides the system with a graceful way of handling perpetual novelty." New rules are bred from strong ones by a genetic algorithm. [C, H4]
- **The bucket brigade:** a move that prepares a later win earns nothing at the time. So a rule that is rewarded passes some of its gain back to the rules that set it up. [C, H3]
- **Internal model:** a grouping of situations into kinds, with rules for what follows what. It lets the system anticipate. It can be tacit, as in bacteria swimming up a chemical gradient, or explicit, as in a person thinking ahead. [C, H3] Gell-Mann's "schema" is his "internal model". [C, H12] Holland's own "schema" is something else (no. 3). **Tell the reader once. [S]**

**6. Complex adaptive systems (*Hidden Order*, 1995; Echo).** A large number of agents "that adapt or learn as they interact": traders in a market, organisms in an ecosystem, antibodies in the immune system. [C, H6]
- *Hidden Order* gives four properties (aggregation, nonlinearity, flows, diversity) and three mechanisms (tags, internal models, building blocks). [C, via H11, pp. 10–37] A **tag** is an outward mark by which agents recognise each other. **Flows:** people come and go, and the city or economy stays. [C, H11]
- **Echo** put this in a computer: agents with tags fight, trade and mate over resources. He meant such models as thought experiments, not predictions. [C, H3, H11]

**7. Emergence (*Emergence: From Chaos to Order*, 1998).**
- **Example:** chess. A few rules allow more games than can be counted. Patterns recur in them, such as the pin and the gambit, and good players think in those. They "cannot contradict the rules of the game, but they are emergent in the sense that they are not obtainable by simply 'summing up' the rules applying to individual pieces". [C, H6]
- "The laws of each level are constrained by, but not fully determined by, the laws of the previous level." [C, H6]
- **Yet this is no farewell to reduction.** "[E]mergence in rule-governed systems comes close to being the obverse of reduction" (p. 8). [C, via H7; bracket mine] When regularities persist one can "move the description up a level", where "a simpler, 'derived' dynamics can be found" (p. 201). [C, via H7] The study of emergence is tied to specifying "a large, complicated domain via a small set of 'laws'" (p. 123). [C, via H7]
- **For the page [S]:** wholes have patterns of their own, not a plain sum of the parts, and one studies them by finding the few rules that generate them. Both halves are his.
- **Constrained generating procedures** are his general form for this: simple mechanisms, each with a state and inputs, wired so that one's output is another's input. [C, H8]

## 4. Critics and replies

**Melanie Mitchell, Stephanie Forrest and Holland himself (1992–93), on building blocks.** They built a problem made of ready building blocks, a "royal road" on which the genetic algorithm should do best. A simple rival that flips one symbol at a time and keeps what does no harm solved it about ten times faster: 6,179 evaluations on average against 61,334. The cause was "hitchhiking": when a good block spreads, useless symbols beside it spread too, and crowd out good blocks elsewhere. They then worked out the conditions under which the genetic algorithm would win. [C, H10] **The best critic for the page: the idea tested by its author.** In 2016 Forrest and Mitchell still called it "most controversial" how far adaptive systems are "actually governed by Holland's proposed principles". [C, H3]

**Richard Smith and Mark Bedau (2000), on complex adaptive systems.** They ran Echo and asked whether it does what the theory says. It showed no "diversity of hierarchically organized aggregates": agents did not build up into larger wholes. The mechanisms were there because they had been put in. They add that it shows "that we don't fully grasp the theory". [C, H11]

**Cosma Shalizi (1998), on *Emergence*.** One would like "a nice, crisp definition" of the emergent; "None is forthcoming, and Holland is frank about this". Nor does the book say how to pick the right higher-level description among the vast number possible. [C, H8]

## 5. What other pages attribute

- CAS *Core concepts*: l.20 and l.30 carry the two untraced quotations; correct both. L.18, *Contested receptions* (l.24–30), *Key persons* (l.18) and the hub (l.23) tell of a "Holland camp" and a "Kauffman camp". **No source found.** Give the difference in their own words or cut.
- CAS *Methodologies*, *Applications* (stock market), *Evolutionary computation*, *Mitchell*: consistent with H3 and H10.
- *Axelrod* (l.12, 42) and this page: the BACH group at Michigan. [U] H3 does not tell it. Cut.

## 6. References ready to paste

Existing entries, unchanged: `holland-1975`, `holland-1995`, `holland-1998`, `holland-2012` (on the page); `mitchell-1992` (copy from CAS). New:

- <span id="forrest-2016"></span>**[Forrest, Stephanie](https://en.wikipedia.org/wiki/Stephanie_Forrest)** and [Melanie Mitchell](/positioning/persons/m/mitchell/) (2016). [Adaptive computation: the multidisciplinary legacy of John H. Holland](https://doi.org/10.1145/2964342). *Communications of the ACM* 59(8): 58–63.
- <span id="holland-1986"></span>**Holland, John H.**, [Keith J. Holyoak](https://en.wikipedia.org/wiki/Keith_Holyoak), [Richard E. Nisbett](https://en.wikipedia.org/wiki/Richard_E._Nisbett) and [Paul R. Thagard](https://en.wikipedia.org/wiki/Paul_Thagard) (1986). [*Induction: Processes of Inference, Learning, and Discovery*](https://doi.org/10.7551/mitpress/3729.001.0001). Cambridge, MA: MIT Press.
- <span id="holland-1992"></span>**Holland, John H.** (1992). [Genetic algorithms](https://doi.org/10.1038/scientificamerican0792-66). *Scientific American* 267(1): 66–72.
- <span id="holland-2007"></span>**Holland, John H.** (2007). [Emergence: questions and answers](https://www.pbs.org/wgbh/nova/article/holland-emergence). *NOVA*, PBS.
- <span id="holland-2012b"></span>**Holland, John H.** (2012). [Genetic algorithms](http://www.scholarpedia.org/article/Genetic_algorithms). *Scholarpedia* 7(12): 1482.
- <span id="mitchell-1993b"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)**, John H. Holland and [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) (1993). [When will a genetic algorithm outperform hill climbing?](https://proceedings.neurips.cc/paper/1993/file/ab88b15733f543179858600245108dd8-Paper.pdf) *Advances in Neural Information Processing Systems* 6.
- <span id="shalizi-1998"></span>**[Shalizi, Cosma](https://en.wikipedia.org/wiki/Cosma_Shalizi)** (1998). [Review of *Emergence: From Chaos to Order*](https://bactra.org/reviews/holland-on-emergence/). *The Bactra Review*.
- <span id="smith-2000"></span>**Smith, Richard M.** and [Mark A. Bedau](https://en.wikipedia.org/wiki/Mark_Bedau) (2000). [Is Echo a complex adaptive system?](https://doi.org/10.1162/106365600568248) *Evolutionary Computation* 8(4): 419–442.

## 7. Open checks and blocked

- [U] Birthplace and birth date; Burks as supervisor; the BACH group; a physics degree at MIT.
- None of Holland's books was opened (book wording is via H7, H8, H11); nothing found on the argument of *Signals and Boundaries*.
- **Blocked:** University of Michigan news and library pages; the publisher's copy of H3 (authors' copy used).

## 8. Placement and discard

**Placement options [S]**
- The Royal Road can be told here in full, with *Mitchell* and CAS *Methodologies* pointing, or the other way round.
- See also: CAS and *Evolutionary computation*; drop *Formation and roots*, which sits under the hub.

**Discard:** the proof of the schema theorem; the two-armed bandit; the BACH section; the stock market model beyond a pointer to *Arthur*.
