---
layout: default
lastmod: 2026-12-25
title: "CAS — Methodologies"
description: "How complex adaptive systems are studied: agent-based models, genetic algorithms, network analysis and simulation that grows a pattern from rules."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Complex Adaptive Systems](/positioning/subjects/c/complex-adaptive-systems/) > Methodologies

# Methodologies

Much of the work on [complex adaptive systems](/positioning/subjects/c/complex-adaptive-systems/) builds a model from the bottom up. Instead of writing equations for the totals and solving for a state of balance, one states what the single parts do and how they are connected, and watches what comes of it.

---

## Agent-based modelling

In an **agent-based model** rules are given to many single actors, the *agents*, and they are left to act on each other, usually in a computer.

In [Thomas Schelling](/positioning/persons/s/schelling/)'s segregation model, coins on a board move if too few of their neighbours are of their own kind. If each wants at least half, large areas of one kind soon form; if each is content with a third, the effect is much weaker. One cannot, he concluded, predict the whole from the wishes ([1971](#schelling-1971)).

[Robert Axelrod](/positioning/persons/a/axelrod/) let programs play the *iterated prisoner's dilemma*, a repeated game in which each side can cooperate or not. *Tit for tat*, which cooperates first and then does what the other did last, won both tournaments. Cooperation, Axelrod concluded, needs no central authority if the same two are likely to meet again ([1984](#axelrod-1984)). Objections are told on [his page](/positioning/persons/a/axelrod/).

[Joshua Epstein and Robert Axtell](#epstein-1996)'s *Sugarscape* (1996) is an artificial society whose members gather, trade, move and reproduce. [John Holland](/positioning/persons/h/holland/)'s *Echo* is a model of creatures that fight, trade and mate ([*Hidden Order*](#holland-1995), 1995). Ready-made software such as [NetLogo](https://en.wikipedia.org/wiki/NetLogo) and [Mesa](https://github.com/mesa/mesa) is used to build such models.

---

## Genetic algorithms

Holland's **genetic algorithm** looks for a good solution as evolution might ([1975](#holland-1975)). Many candidates are written as strings of symbols and tested. The fitter ones are selected, parts of two are recombined (*crossover*), and now and then a symbol is changed (*mutation*). This is repeated over many generations.

A **schema** is a pattern of symbols at some places of a string, with the others left open. Holland's *schema theorem* says that short patterns that do better than average can be expected to be carried by more strings in the next generation, and he held that the strength of the method lies in testing very many such patterns at once (*implicit parallelism*). [Melanie Mitchell](/positioning/persons/m/mitchell/), Stephanie Forrest and Holland put the idea that short good patterns, the *building blocks*, do the work to a test, the *Royal Road* functions ([1992](#mitchell-1992)). In later experiments a simple hill-climbing program was about ten times faster on them, ([1998](#mitchell-1998)).

The genetic algorithm is one of several methods of [evolutionary computation](/positioning/subjects/e/evolution/evolutionary-computation/).

---

## Network analysis

Agents and their connections can be treated as a *network* of nodes and links, and one measures how many links a node has, how long the paths are and how closely neighbours are connected among themselves. A network with links placed at random serves for comparison. Two well-known kinds are *small-world* networks ([Watts and Strogatz](#watts-1998), 1998) and *scale-free* networks ([Barabási and Albert](#barabasi-1999), 1999), described under [adjacent traditions](/positioning/subjects/c/complex-adaptive-systems/adjacent-traditions/). Where the network and what happens on it change each other, it is called *adaptive* ([Gross and Blasius](#gross-2008), 2008).

---

## Growing a pattern

A simulation of this kind is often meant to show how a pattern *can* arise from given rules, and not to forecast what will happen in a particular case. [Epstein](#epstein-2005) (2005) calls such explanation *generative*: "If you didn't grow it, you didn't explain it." The test is whether plausible rules for the parts produce the pattern to be explained. Epstein rejects the converse of that saying: since several sets of rules may grow the same pattern, growing it does not show that the rules are the right ones. To check a model one runs it many times, varies its settings to see on which of them the result depends, has others rebuild it, and compares it with data.

Whether an explanation that cannot predict is an explanation is disputed, as told under [contested receptions](/positioning/subjects/c/complex-adaptive-systems/contested-receptions/).

## References

- <span id="axelrod-1984"></span>**[Axelrod, Robert](/positioning/persons/a/axelrod/)** (1984). *The Evolution of Cooperation*. New York: Basic Books.
- <span id="barabasi-1999"></span>**[Barabási, Albert-László](/positioning/persons/b/barabasi/)** and [Réka Albert](https://en.wikipedia.org/wiki/R%C3%A9ka_Albert) (1999). [Emergence of scaling in random networks](https://doi.org/10.1126/science.286.5439.509). *Science* 286(5439): 509–512.
- <span id="epstein-2005"></span>**[Epstein, Joshua M.](https://en.wikipedia.org/wiki/Joshua_M._Epstein)** (2005). [Remarks on the foundations of agent-based generative social science](https://www.brookings.edu/wp-content/uploads/2016/06/CSED_wp41.pdf). CSED Working Paper 41. Washington, DC: Brookings Institution.
- <span id="epstein-1996"></span>**[Epstein, Joshua M.](https://en.wikipedia.org/wiki/Joshua_M._Epstein)** and [Robert Axtell](https://en.wikipedia.org/wiki/Robert_Axtell) (1996). [*Growing Artificial Societies: Social Science from the Bottom Up*](https://doi.org/10.7551/mitpress/3374.001.0001). Cambridge, MA: MIT Press.
- <span id="gross-2008"></span>**Gross, Thilo** and Bernd Blasius (2008). [Adaptive coevolutionary networks: a review](https://doi.org/10.1098/rsif.2007.1229). *Journal of the Royal Society Interface* 5(20): 259–271.
- <span id="holland-1975"></span>**[Holland, John H.](/positioning/persons/h/holland/)** (1975). [*Adaptation in Natural and Artificial Systems*](https://doi.org/10.7551/mitpress/1090.001.0001). Ann Arbor: University of Michigan Press (linked: the MIT Press reissue, 1992).
- <span id="holland-1995"></span>**[Holland, John H.](/positioning/persons/h/holland/)** (1995). *Hidden Order: How Adaptation Builds Complexity*. Reading, MA: Addison-Wesley.
- <span id="mitchell-1998"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)** and [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) (1998). [Fitness landscapes: Royal Road functions](https://melaniemitchell.me/PapersContent/handbook-of-ec-rr.pdf). In *Handbook of Evolutionary Computation*.
- <span id="mitchell-1992"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)**, [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) and [John H. Holland](/positioning/persons/h/holland/) (1992). The royal road for genetic algorithms: fitness landscapes and GA performance. In Francisco J. Varela and Paul Bourgine (eds), *Toward a Practice of Autonomous Systems: Proceedings of the First European Conference on Artificial Life*, 245–254. Cambridge, MA: MIT Press.
- <span id="schelling-1971"></span>**[Schelling, Thomas C.](/positioning/persons/s/schelling/)** (1971). [Dynamic models of segregation](https://doi.org/10.1080/0022250X.1971.9989794). *Journal of Mathematical Sociology* 1(2): 143–186.
- <span id="watts-1998"></span>**[Watts, Duncan J.](https://en.wikipedia.org/wiki/Duncan_J._Watts)** and [Steven H. Strogatz](https://en.wikipedia.org/wiki/Steven_Strogatz) (1998). [Collective dynamics of 'small-world' networks](https://doi.org/10.1038/30918). *Nature* 393(6684): 440–442.
