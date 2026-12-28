---
layout: default
lastmod: 2026-12-25
title: "Methods and uses"
description: "How complex adaptive systems are studied, by agent-based models, genetic algorithms and networks, and their uses from economics and ecology to epidemics."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Complex Adaptive Systems](/positioning/subjects/c/complex-adaptive-systems/) > Methods and uses

# Methods and uses

Much of the work on [complex adaptive systems](/positioning/subjects/c/complex-adaptive-systems/) builds a model from the bottom up. Instead of writing equations for the totals and solving for a state of balance, one states what the single parts do and how they are connected, and watches what comes of it. In some fields such models are compared with data; in others the field's terms serve as a way of describing what is studied.

---

## Agent-based models

In an **agent-based model**, the field's best-known method, rules are given to many single actors, the *agents*, and they are left to act on each other, usually in a computer.

**The segregation model** of [Thomas Schelling](/positioning/persons/s/schelling/) is an early example. It shows how a town can become sharply divided although each would be content in a mixed one. Coins on a board move if too few of their neighbours are of their own kind. If each wants at least half, large areas of one kind soon form; if each is content with a third, the effect is much weaker. One cannot, he concluded, predict the whole from the wishes ([1971](#schelling-1971)).

**The iterated prisoner's dilemma** is a repeated game in which each side can cooperate or not. [Robert Axelrod](/positioning/persons/a/axelrod/) let programs play it against each other. *Tit for tat*, which cooperates first and then does what the other did last, won both his tournaments. Cooperation, Axelrod concluded, needs no central authority if the same two are likely to meet again ([1984](#axelrod-1984)). Objections are told on [Axelrod's page](/positioning/persons/a/axelrod/).

**Artificial societies.** [Joshua Epstein and Robert Axtell](#epstein-1996)'s *Sugarscape* (1996) is an artificial society whose members gather, trade, move and reproduce. [John Holland](/positioning/persons/h/holland/)'s *Echo* is a model of creatures that fight, trade and mate ([*Hidden Order*](#holland-1995), 1995). Ready-made software such as [NetLogo](https://en.wikipedia.org/wiki/NetLogo) and [Mesa](https://github.com/mesa/mesa) is used to build such models.

**Growing a pattern.** A simulation of this kind is often meant to show how a pattern *can* arise from given rules, and not to forecast a particular case. [Epstein](#epstein-2005) (2005) calls such explanation *generative*: "If you didn't grow it, you didn't explain it." The test is whether plausible rules for the parts produce the pattern to be explained. He rejects the converse of that saying: since several sets of rules may grow the same pattern, growing it does not show that the rules are the right ones. To check a model one runs it many times, varies its settings to see on which of them the result depends, has others rebuild it, and compares it with data. Whether an explanation that cannot predict is an explanation is [disputed](/positioning/subjects/c/complex-adaptive-systems/disputes-and-neighbours/).

---

## Genetic algorithms

Holland's **genetic algorithm** looks for a good solution as evolution might ([1975](#holland-1975)). Many candidates are written as strings of symbols and tested. The fitter ones are selected, parts of two are recombined (*crossover*), and now and then a symbol is changed (*mutation*). This is repeated over many generations.

**The schema theorem.** A *schema* is here a pattern of symbols at some places of a string, with the others left open. Holland's theorem says that short patterns that do better than average can be expected to be carried by more strings in the next generation. The strength of the method, Holland held, lies in testing very many such patterns at once (*implicit parallelism*).

**The Royal Road.** The idea that short good patterns, the *building blocks*, do the work was put to a test by [Melanie Mitchell](/positioning/persons/m/mitchell/), Stephanie Forrest and Holland on the *Royal Road* functions, made for the purpose ([1992](#mitchell-1992)). In later experiments a simple *hill-climbing* program, which changes one symbol at a time and keeps what does no harm, was about ten times faster on them ([1998](#mitchell-1998)).

The genetic algorithm is one of several methods of [evolutionary computation](/positioning/subjects/e/evolution/evolutionary-computation/).

---

## Networks

Agents and their connections can be treated as a *network* of nodes and links, and one measures how many links a node has, how long the paths are and how closely neighbours are connected among themselves. A network with links placed at random serves for comparison.

- **Small-world networks**: neighbours are closely linked with one another, and yet a few long links make all paths short ([Watts and Strogatz](#watts-1998), 1998).
- **Scale-free networks**: a few nodes have very many links. [Albert-László Barabási](/positioning/persons/b/barabasi/) and Réka Albert found this in many networks and explained it by growth and *preferential attachment*: newcomers join those that already have many ([1999](#barabasi-1999)). [Anna Broido and Aaron Clauset](#broido-2019) (2019), testing nearly a thousand networks, concluded that such networks are rare; Barabási's answer is told on [his page](/positioning/persons/b/barabasi/).
- **Adaptive networks**: the network and what happens on it change each other ([Gross and Blasius](#gross-2008), 2008).

---

## Economics

**Complexity economics** is the name [W. Brian Arthur](/positioning/persons/a/arthur/) gives to the study of an economy that is always in the making and need not be in equilibrium ([1999](#arthur-1999)). He showed in a model that with *increasing returns*, where what is ahead gets further ahead, small early events can decide which technology or firm wins ([1989](#arthur-1989); see [path dependence](/positioning/subjects/c/complex-adaptive-systems/ideas-and-roots/)).

**The El Farol problem** asks how one chooses when everything depends on what others choose ([Arthur](#arthur-1994b), 1994): a bar is pleasant only if not too many come, and each guest has to guess what the rest will do.

**The Santa Fe Artificial Stock Market**, built by Arthur, Holland and others, has traders who learn. When they change their rules quickly, small bubbles and crashes appear ([1997](#arthur-1997)); prices then differ from those of textbook theory by two or three per cent, Arthur notes ([2021](#arthur-2021)).

[Eric Beinhocker](#beinhocker-2006)'s *The Origin of Wealth* (2006) presents this economics to general readers. The older and wider field is told under [evolution and economic change](/positioning/subjects/e/evolution/economic-change/).

---

## Biology and ecology

**Cells and organisms.** In [Stuart Kauffman](/positioning/persons/k/kauffman/)'s [networks of genes](/positioning/subjects/c/complex-adaptive-systems/ideas-and-roots/) each pattern into which a network settles stands, he proposed, for a kind of cell ([1969](#kauffman-1969)). The immune system is one of Holland's standing examples of an adaptive system ([1995](#holland-1995)), and ant colonies and the brain are among Mitchell's examples of complex systems ([2014](#mitchell-2014)).

**Ecosystems.** [Simon Levin](#levin-1998) (1998) describes ecosystems and the whole living world as complex adaptive systems. [Robert May](#may-1972) (1972) showed that large systems connected at random tend to become unstable as they grow larger or more closely connected, against the belief that complexity makes for stability.

**The adaptive cycle.** [C. S. Holling](/positioning/persons/h/holling/), who had distinguished [resilience](/positioning/subjects/c/complex-adaptive-systems/ideas-and-roots/) from stability, later described four phases through which an ecosystem passes: exploitation (quick growth), conservation, release and reorganisation ([1986](#holling-1986)). His work became a basis for the study of *social-ecological systems*, people and nature taken together.

---

## Artificial life

[Christopher Langton](/positioning/persons/l/langton/) proposed to study "life-as-it-could-be" by making systems that behave like living things ([1989](#langton-1989)), and gave **artificial life** its name. [Tom Ray](https://en.wikipedia.org/wiki/Thomas_S._Ray)'s *Tierra* ([1991](#ray-1991)) is a world of programs that copy themselves and compete for computer time and memory, in which parasites arose that had not been written in. Whether any artificial world goes on producing novelty as life does (*open-ended evolution*) is an open question: no program, Tierra included, had clearly shown it, wrote [Mark Bedau](/positioning/persons/b/bedau/) in [1998](#bedau-1998). Whether such programs could be alive is told under [life as organisation](/positioning/subjects/l/life/life-as-organisation/#artificial-life).

---

## Organisations

Writers on management have applied the ideas to organisations. For the organisation theorist [Philip Anderson](#anderson-philip-1999) (1999) managers do not lay down the solutions but shape the surroundings in which people find them by *self-organisation*.

[Dave Snowden](https://en.wikipedia.org/wiki/Dave_Snowden)'s [**Cynefin**](#cynefin) framework treats complexity as one of five domains in which a decision may have to be made, beside the *clear*, the *complicated*, the *chaotic* and *confusion*. In the complicated domain an expert can find out what follows from what. The complex one can be understood only by dealing with it.

Whether an organisation is a complex adaptive system is [disputed](/positioning/subjects/c/complex-adaptive-systems/disputes-and-neighbours/).

---

## Epidemics and cities

Agent-based models are used to study how an infection spreads among individuals who differ in their contacts and behaviour. During the COVID-19 pandemic [OpenABM-Covid19](#hinch-2021), for example, was used in England to test the design of contact-tracing apps and to model hospital admissions. The same approach is used for traffic ([MATSim](#horni-2016)) and for land use and the choice of homes in towns ([Huang and others](#huang-2014), 2014).

---

## References

- <span id="anderson-philip-1999"></span>**Anderson, Philip** (1999). [Perspective: complexity theory and organization science](https://doi.org/10.1287/orsc.10.3.216). *Organization Science* 10(3): 216–232.
- <span id="arthur-1989"></span>**[Arthur, W. Brian](/positioning/persons/a/arthur/)** (1989). [Competing technologies, increasing returns, and lock-in by historical events](https://doi.org/10.2307/2234208). *Economic Journal* 99(394): 116–131.
- <span id="arthur-1994b"></span>**[Arthur, W. Brian](/positioning/persons/a/arthur/)** (1994). [Inductive reasoning and bounded rationality](https://sites.santafe.edu/~wbarthur/Papers/El_Farol.pdf). *American Economic Review* 84(2): 406–411.
- <span id="arthur-1999"></span>**[Arthur, W. Brian](/positioning/persons/a/arthur/)** (1999). [Complexity and the economy](https://doi.org/10.1126/science.284.5411.107). *Science* 284(5411): 107–109.
- <span id="arthur-2021"></span>**[Arthur, W. Brian](/positioning/persons/a/arthur/)** (2021). [Foundations of complexity economics](https://doi.org/10.1038/s42254-020-00273-3). *Nature Reviews Physics* 3(2): 136–145.
- <span id="arthur-1997"></span>**[Arthur, W. Brian](/positioning/persons/a/arthur/)**, [John H. Holland](/positioning/persons/h/holland/), Blake LeBaron, [Richard Palmer](https://en.wikipedia.org/wiki/Richard_G._Palmer) and Paul Tayler (1997). [Asset pricing under endogenous expectations in an artificial stock market](https://doi.org/10.1201/9780429496639-2). In W. Brian Arthur, Steven N. Durlauf and David A. Lane (eds), *The Economy as an Evolving Complex System II*, 15–44. Reading, MA: Addison-Wesley (linked: the CRC Press reissue, 2018).
- <span id="axelrod-1984"></span>**[Axelrod, Robert](/positioning/persons/a/axelrod/)** (1984). *The Evolution of Cooperation*. New York: Basic Books.
- <span id="barabasi-1999"></span>**[Barabási, Albert-László](/positioning/persons/b/barabasi/)** and [Réka Albert](https://en.wikipedia.org/wiki/R%C3%A9ka_Albert) (1999). [Emergence of scaling in random networks](https://doi.org/10.1126/science.286.5439.509). *Science* 286(5439): 509–512.
- <span id="bedau-1998"></span>**[Bedau, Mark A.](/positioning/persons/b/bedau/)** (1998). [Four puzzles about life](https://doi.org/10.1162/106454698568486). *Artificial Life* 4(2): 125–140.
- <span id="beinhocker-2006"></span>**[Beinhocker, Eric D.](https://www.inet.ox.ac.uk/people/eric-beinhocker)** (2006). [*The Origin of Wealth: Evolution, Complexity, and the Radical Remaking of Economics*](https://archive.org/details/originofwealthev00bein). Boston: Harvard Business School Press.
- <span id="broido-2019"></span>**Broido, Anna D.** and [Aaron Clauset](https://en.wikipedia.org/wiki/Aaron_Clauset) (2019). [Scale-free networks are rare](https://doi.org/10.1038/s41467-019-08746-5). *Nature Communications* 10: 1017.
- <span id="cynefin"></span>**Cynefin.io** (n.d.). [Cynefin](https://cynefin.io/wiki/Cynefin). The Cynefin Company wiki.
- <span id="epstein-2005"></span>**[Epstein, Joshua M.](https://en.wikipedia.org/wiki/Joshua_M._Epstein)** (2005). [Remarks on the foundations of agent-based generative social science](https://www.brookings.edu/wp-content/uploads/2016/06/CSED_wp41.pdf). CSED Working Paper 41. Washington, DC: Brookings Institution.
- <span id="epstein-1996"></span>**[Epstein, Joshua M.](https://en.wikipedia.org/wiki/Joshua_M._Epstein)** and [Robert Axtell](https://en.wikipedia.org/wiki/Robert_Axtell) (1996). [*Growing Artificial Societies: Social Science from the Bottom Up*](https://doi.org/10.7551/mitpress/3374.001.0001). Cambridge, MA: MIT Press.
- <span id="gross-2008"></span>**Gross, Thilo** and Bernd Blasius (2008). [Adaptive coevolutionary networks: a review](https://doi.org/10.1098/rsif.2007.1229). *Journal of the Royal Society Interface* 5(20): 259–271.
- <span id="hinch-2021"></span>**Hinch, Robert**, and others (2021). [OpenABM-Covid19—An agent-based model for non-pharmaceutical interventions against COVID-19 including contact tracing](https://doi.org/10.1371/journal.pcbi.1009146). *PLOS Computational Biology* 17(7): e1009146.
- <span id="holland-1975"></span>**[Holland, John H.](/positioning/persons/h/holland/)** (1975). [*Adaptation in Natural and Artificial Systems*](https://doi.org/10.7551/mitpress/1090.001.0001). Ann Arbor: University of Michigan Press (linked: the MIT Press reissue, 1992).
- <span id="holland-1995"></span>**[Holland, John H.](/positioning/persons/h/holland/)** (1995). *Hidden Order: How Adaptation Builds Complexity*. Reading, MA: Addison-Wesley.
- <span id="holling-1986"></span>**[Holling, C. S.](/positioning/persons/h/holling/)** (1986). [The resilience of terrestrial ecosystems: local surprise and global change](https://pure.iiasa.ac.at/id/eprint/2751/1/XB-86-703.pdf). In William C. Clark and R. E. Munn (eds), *Sustainable Development of the Biosphere*, 292–317. Cambridge: Cambridge University Press.
- <span id="horni-2016"></span>**Horni, Andreas**, Kai Nagel and Kay W. Axhausen (eds) (2016). [*The Multi-Agent Transport Simulation MATSim*](https://doi.org/10.5334/baw). London: Ubiquity Press.
- <span id="huang-2014"></span>**Huang, Qingxu**, Dawn C. Parker, Tatiana Filatova and Shipeng Sun (2014). [A review of urban residential choice models using agent-based modeling](https://doi.org/10.1068/b120043p). *Environment and Planning B: Planning and Design* 41(4): 661–689.
- <span id="kauffman-1969"></span>**[Kauffman, Stuart A.](/positioning/persons/k/kauffman/)** (1969). [Metabolic stability and epigenesis in randomly constructed genetic nets](https://doi.org/10.1016/0022-5193%2869%2990015-0). *Journal of Theoretical Biology* 22(3): 437–467.
- <span id="langton-1989"></span>**[Langton, Christopher G.](/positioning/persons/l/langton/)** (ed.) (1989). *Artificial Life: The Proceedings of an Interdisciplinary Workshop on the Synthesis and Simulation of Living Systems* (Santa Fe Institute Studies in the Sciences of Complexity 6). Redwood City, CA: Addison-Wesley.
- <span id="levin-1998"></span>**[Levin, Simon A.](https://en.wikipedia.org/wiki/Simon_A._Levin)** (1998). [Ecosystems and the biosphere as complex adaptive systems](https://doi.org/10.1007/s100219900037). *Ecosystems* 1(5): 431–436.
- <span id="may-1972"></span>**[May, Robert M.](https://en.wikipedia.org/wiki/Robert_May,_Baron_May_of_Oxford)** (1972). [Will a large complex system be stable?](https://doi.org/10.1038/238413a0) *Nature* 238(5364): 413–414.
- <span id="mitchell-2014"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)** (2014). [How can the study of complexity transform our understanding of the world?](https://melaniemitchell.me/EssaysContent/MitchellBigQuestionsEssay.pdf) *Big Questions Online*.
- <span id="mitchell-1998"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)** and [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) (1998). [Fitness landscapes: Royal Road functions](https://melaniemitchell.me/PapersContent/handbook-of-ec-rr.pdf). In *Handbook of Evolutionary Computation*.
- <span id="mitchell-1992"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)**, [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) and [John H. Holland](/positioning/persons/h/holland/) (1992). The royal road for genetic algorithms: fitness landscapes and GA performance. In Francisco J. Varela and Paul Bourgine (eds), *Toward a Practice of Autonomous Systems: Proceedings of the First European Conference on Artificial Life*, 245–254. Cambridge, MA: MIT Press.
- <span id="ray-1991"></span>**[Ray, Thomas S.](https://en.wikipedia.org/wiki/Thomas_S._Ray)** (1991). [An approach to the synthesis of life](https://tomray.me/pubs/alife2/Ray1991AnApproachToTheSynthesisOfLife.pdf). In Christopher G. Langton, Charles Taylor, J. Doyne Farmer and Steen Rasmussen (eds), *Artificial Life II* (Santa Fe Institute Studies in the Sciences of Complexity 10), 371–408. Redwood City, CA: Addison-Wesley.
- <span id="schelling-1971"></span>**[Schelling, Thomas C.](/positioning/persons/s/schelling/)** (1971). [Dynamic models of segregation](https://doi.org/10.1080/0022250X.1971.9989794). *Journal of Mathematical Sociology* 1(2): 143–186.
- <span id="watts-1998"></span>**[Watts, Duncan J.](https://en.wikipedia.org/wiki/Duncan_J._Watts)** and [Steven H. Strogatz](https://en.wikipedia.org/wiki/Steven_Strogatz) (1998). [Collective dynamics of 'small-world' networks](https://doi.org/10.1038/30918). *Nature* 393(6684): 440–442.
