# Holland — checked material for the rework

2026-12-24. Checked at the source named unless marked UNCHECKED. **FM** = `forrest-2016`, **SA** = `holland-1992`, **SP** = `holland-2012b` (all on the page). **HM** = Holland and Miller 1991 (below). Older findings: `git show f8b77218:submissions/holland-research.md`. None of his books was open.

## Inbound: what linking pages rely on

- methodologies, formation-and-roots, evolutionary-computation: genetic algorithm, crossover, mutation, *schema theorem*, *implicit parallelism*. **Content held, the names missing** except the first.
- formation-and-roots: *classifier systems*; the *BACH group*; the adaptive unit as object of study. **Content of the first held; the rest missing.** `axelrod`: the meetings at Michigan. **Missing.**
- contested-receptions: *adaptive agent* against *complex adaptive system*. **Missing.** `gell-mann`: *internal model* is his *schema*. **Held**, without the warning that Holland's own *schema* is something else.
- core-concepts: internal models; emergence as "the obverse of reduction". **Held.**
- key-persons, CAS index: many agents, rules that compete, groups, Smith and Bedau on Echo. **Held.**
- methodologies: Echo; Royal Road. `mitchell` points here for the test. **Held; keep the result, and the name.**
- `arthur`, applications: the artificial stock market (1997): traders whose rules compete. **Missing.**

## Names to restore

- **Genetic algorithm.** By his account a technique of the mid-1960s (SA); the book is of 1975. Hans Bremermann had tried a kind of mating before him (SA). His own part: recombination, with a theory of why it works. Who coined the name: UNCHECKED; do not credit him with it.
- **Crossover** (two rows exchange ends) and **mutation** (a rare change of one sign).
- **Schema theorem.** A *schema* is a pattern of signs at some places, the rest open. The theorem gives how many rows are expected to carry it in the *next* generation: more if its carriers do better than average, fewer if crossing or mutation tends to break it (SP). So short, good patterns spread.
- **Building blocks**: such patterns, put together into larger ones. "The Building Block Hypothesis (Holland, 1975/1992)" is the wording of the paper of 1993, which he co-wrote.
- **Implicit parallelism.** Testing a few thousand rows tests a far larger number of patterns (SA).
- **Exploration and exploitation.** Trying new things against using what works. He put it as a slot machine with two arms, the *two-armed bandit*, after Bellman and others (FM). Who coined the names: UNCHECKED.
- **Classifier systems.** If-then rules that compete; the *bucket brigade* passes reward back; a genetic algorithm breeds new rules. Early paper: 1978. FM: a forerunner of today's reinforcement learning.
- **Adaptive agent; complex adaptive system** (HM, p. 365). A system is *complex* if it is a network of interacting agents, if a behaviour of the whole emerges from what they do, and if that can be described without knowing each agent in detail. An agent is *adaptive* if its actions can be given a value, such as payoff or fitness, and it behaves so as to increase this value over time. A complex adaptive system contains such agents, each part of the others' environment.
- **Tags, aggregation** (*Hidden Order*). Tags are marks by which agents know each other. Aggregation: agents forming larger ones.
- **Emergence; constrained generating procedures.** His general form: simple mechanisms, each with a state and inputs, wired together (Shalizi).
- ***Signals and Boundaries*** (2012). Cells, ecosystems and markets are layers of boundaries and signals; to steer them one must understand how these arose (publisher's text).
- **BACH group.** Arthur Burks, Robert Axelrod, Michael Cohen, Holland; met from the 1980s ([University of Michigan](https://prod.lsa.umich.edu/cscs/about-us/history.html); without *prod.* the site refuses automated requests). Later also Mitchell and W. D. Hamilton.

## Critics

- **Royal Road** (1992–93): target, the building-block hypothesis; he took part. **Smith and Bedau** (2000): target, the theory of *Hidden Order* as shown in Echo. FM say otherwise: Echo's agents did form trading relations and symbiotic groups. **Shalizi**: target, *Emergence*.

## Present page

- No statement found that its reference contradicts.

## References to add

- <span id="holland-1978"></span>**Holland, John H.** and Judith S. Reitman (1978). [Cognitive systems based on adaptive algorithms](https://doi.org/10.1016/B978-0-12-737550-2.50020-8). In *Pattern-Directed Inference Systems*: 313–329 (editors and place UNCHECKED).
- <span id="holland-1991"></span>**Holland, John H.** and John H. Miller (1991). [Artificial adaptive agents in economic theory](https://jhmsfi.github.io/papers/aaa.pdf). *American Economic Review* 81 (Papers and Proceedings, May 1991): 365–370.
- <span id="holland-2012"></span>**Holland, John H.** (2012). [*Signals and Boundaries: Building Blocks for Complex Adaptive Systems*](https://doi.org/10.7551/mitpress/9412.001.0001). Cambridge, MA: MIT Press.
- `arthur-1997`: copy from `persons/a/arthur.md`. `mitchell-1992`: from `subjects/c/complex-adaptive-systems/methodologies.md`.

## Linking pages

- core-concepts: "Holland distinguishes adaptation (population-level …) from learning (individual-level …)": no source there, and none found. HM's definition of *adaptive* covers both; FM: internal models are learned over evolution or over one life. Reword.
- methodologies: "exponentially increasing": SP gives the next generation only; growth goes on only while the advantage lasts (my inference).
- No post or ring page links here. Namesake: Nancy Holland (deconstruction), rightly not linked.
