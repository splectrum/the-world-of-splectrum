---
layout: default
lastmod: 2026-05-25
title: "CAS — Methodologies"
description: "How complex adaptive systems are studied from the bottom up, with agent-based models, genetic algorithms, network analysis and generative simulation."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Complex Adaptive Systems](/positioning/subjects/c/complex-adaptive-systems/) > Methodologies

# Methodologies

CAS's methodological signature is bottom-up modeling rather than top-down derivation. Where classical approaches write equations for aggregate behaviour and solve for equilibria, CAS specifies the micro-level — agents, rules, interaction topology — and observes what the macro-level produces. The four methods below share this orientation.

---

## Agent-based modeling

The tradition's signature method. The modeler specifies agents, their internal rules, and the structure of their interactions; global behaviour is observed rather than derived. The epistemic stance is distinctive: model the micro, observe the macro, and treat the gap between them as the phenomenon to be explained.

Key models that shaped the tradition: [Thomas Schelling](#schelling-1971)'s segregation model (1971) showed striking segregation when each wants half its neighbours alike, and slight when each wants a third — a canonical demonstration that individual intentions do not predict aggregate outcomes. [Robert Axelrod](/positioning/persons/a/axelrod/)'s iterated prisoner's dilemma tournaments showed how cooperation can emerge and sustain itself among self-interested agents without central enforcement. [Epstein](#epstein-1996) and [Axtell](#epstein-1996)'s Sugarscape (1996) modeled entire artificial societies — agents gathering resources, trading, migrating, reproducing — to study how wealth distributions, cultural boundaries, and conflict arise from simple behavioural rules. [Holland](/positioning/persons/h/holland/)'s Echo system explored the dynamics of evolving ecological communities.

The tools landscape reflects the method's computational character. [NetLogo](https://en.wikipedia.org/wiki/NetLogo) is the standard teaching and prototyping environment. [Repast](https://en.wikipedia.org/wiki/Repast_(modeling_toolkit)), [MASON](https://en.wikipedia.org/wiki/MASON_(Java)), and [Mesa](https://github.com/mesa/mesa) (Python) serve larger-scale research models. The common pattern: define agents, define interaction rules, run, observe, vary parameters, compare.

---

## Genetic algorithms and evolutionary computation

Holland's original framework, developed from the 1960s at Michigan and formalised in [*Adaptation in Natural and Artificial Systems*](#holland-1975) (1975). The mechanism: a population of candidate solutions, each represented as a string of symbols. Fitness is evaluated; fitter individuals are selected for reproduction. Crossover recombines parts of two parent strings into offspring. Mutation introduces random variation. Across generations, the population explores the solution space and converges toward high-fitness regions.

Holland's schema theorem was his theoretical account: short, low-order schemata (building blocks) of above-average fitness can be expected to be carried by more members of the next generation, and the genetic algorithm's power lies in implicit parallelism — many schemata being tested simultaneously within each generation. The [Royal Road experiments](#mitchell-1992) of [Melanie Mitchell](/positioning/persons/m/mitchell/), Stephanie Forrest and Holland tested the building-blocks hypothesis on a problem made of nothing but such blocks. Later experiments, reported in [1998](#mitchell-1998), found the genetic algorithm about ten times slower than one simple hill-climbing program.

Genetic algorithms sit within a broader evolutionary computation landscape. Genetic programming (Koza) evolves programs rather than fixed-length strings. Evolution strategies (Rechenberg, Schwefel) emphasise real-valued parameters and self-adaptive mutation. All share the variation-and-selection mechanism; they differ in representation and operator design.

---

## Network analysis

Agents and their interactions treated as graph structures — nodes and edges. The graph-theoretic toolkit provides measures for connectivity, clustering, centrality, path length, and community structure. Three network types carry most of the CAS-relevant work.

Random networks ([Erdős](https://en.wikipedia.org/wiki/Paul_Erd%C5%91s)–[Rényi](https://en.wikipedia.org/wiki/Alfr%C3%A9d_R%C3%A9nyi)) connect nodes with uniform probability. They serve as baselines — what network properties look like when there is no organising principle. Small-world networks ([Watts](#watts-1998) and [Strogatz](#watts-1998), 1998) show that a few long-range links in an otherwise local network drastically reduce path lengths while preserving clustering — the "six degrees" phenomenon. Scale-free networks ([Barabási](#barabasi-1999) and [Albert](#barabasi-1999), 1999) are defined by degree distributions following a power law — most nodes have few connections, a few hubs have many. In their model, growth and preferential attachment generate the pattern: new nodes connect preferentially to already-well-connected nodes. How common such networks are is [disputed](/positioning/persons/b/barabasi/).

[Thilo Gross and Bernd Blasius](https://doi.org/10.1098/rsif.2007.1229) (2008) call a network *adaptive* when it changes as agents interact. Links form, strengthen, weaken, and break in response to agents' strategies. The network is not a fixed scaffold on which dynamics play out; it coevolves with the dynamics.

---

## Computer simulation and the generative stance

CAS simulation is typically generative rather than predictive. The goal is to show how a pattern *can* arise from specified micro-level conditions — not to forecast what *will* happen in a specific case. Epstein's formulation: "If you didn't grow it, you didn't explain it." He rejects the converse: growing a pattern is necessary for explaining it, not sufficient. The generative sufficiency test: can the model produce the target macro-pattern from plausible micro-specifications?

This stance is sometimes criticised as unfalsifiable — if the model is not predicting, what would count as failure? The response from within the tradition: generative models are tested by whether they reproduce qualitative patterns (fat-tailed distributions, phase transitions, clustering) under robust parameter ranges, not by point predictions. Sensitivity analysis, parameter sweeps, and replication across platforms serve as the verification toolkit. The deeper claim is that for non-linear, path-dependent systems, point prediction is the wrong standard — the appropriate question is what class of outcomes the micro-level conditions can produce.

Validation remains an open problem. Agent-based models can be calibrated against empirical data, but the many-to-one mapping from micro-specifications to macro-patterns means multiple models can produce the same target pattern. The tradition generally treats this as a feature of the subject matter rather than a methodological defect — but the debate is live.

## References

- <span id="barabasi-1999"></span>**[Barabási, Albert-László](/positioning/persons/b/barabasi/)** and [Réka Albert](https://en.wikipedia.org/wiki/R%C3%A9ka_Albert) (1999). [Emergence of scaling in random networks](https://doi.org/10.1126/science.286.5439.509). *Science* 286(5439): 509–512.
- <span id="epstein-1996"></span>**[Epstein, Joshua M.](https://en.wikipedia.org/wiki/Joshua_M._Epstein)** and [Robert Axtell](https://en.wikipedia.org/wiki/Robert_Axtell) (1996). [*Growing Artificial Societies: Social Science from the Bottom Up*](https://doi.org/10.7551/mitpress/3374.001.0001). Cambridge, MA: MIT Press.
- <span id="holland-1975"></span>**[Holland, John H.](/positioning/persons/h/holland/)** (1975). [*Adaptation in Natural and Artificial Systems*](https://doi.org/10.7551/mitpress/1090.001.0001). Ann Arbor: University of Michigan Press (linked: the MIT Press reissue, 1992).
- <span id="mitchell-1992"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)**, [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) and [John H. Holland](/positioning/persons/h/holland/) (1992). The royal road for genetic algorithms: fitness landscapes and GA performance. In Francisco J. Varela and Paul Bourgine (eds), *Toward a Practice of Autonomous Systems: Proceedings of the First European Conference on Artificial Life*, 245–254. Cambridge, MA: MIT Press.
- <span id="mitchell-1998"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)** and [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) (1998). [Fitness landscapes: Royal Road functions](https://melaniemitchell.me/PapersContent/handbook-of-ec-rr.pdf). In *Handbook of Evolutionary Computation*.
- <span id="schelling-1971"></span>**[Schelling, Thomas C.](/positioning/persons/s/schelling/)** (1971). [Dynamic models of segregation](https://doi.org/10.1080/0022250X.1971.9989794). *Journal of Mathematical Sociology* 1(2): 143–186.
- <span id="watts-1998"></span>**[Watts, Duncan J.](https://en.wikipedia.org/wiki/Duncan_J._Watts)** and [Steven H. Strogatz](https://en.wikipedia.org/wiki/Steven_Strogatz) (1998). [Collective dynamics of 'small-world' networks](https://doi.org/10.1038/30918). *Nature* 393(6684): 440–442.
