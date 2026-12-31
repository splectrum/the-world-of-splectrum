---
layout: default
lastmod: 2026-12-31
title: "Complex Adaptive Systems: Methods and Uses"
description: "How complex adaptive systems are studied, with agent-based models, genetic algorithms and networks, and what for: economics, ecology, life and cities."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Complex Adaptive Systems](/positioning/subjects/c/complex-adaptive-systems/) > Methods and uses

# Complex Adaptive Systems: Methods and Uses

A system in which everything acts on everything else can seldom be calculated. How can one study it all the same? Much of the work on [complex adaptive systems](/positioning/subjects/c/complex-adaptive-systems/) goes from the bottom up. One says what the single parts do and how they are connected, and watches what comes of it.

---

## Agent-based models

**An agent-based model** gives rules to many single actors, the *agents*, and lets them act on one another, usually in a computer. Equations for the whole deal with averages. Here each agent can be different, can learn, and meets only those near to it. The simplest models of the kind are [cellular automata](/positioning/subjects/c/complex-adaptive-systems/ideas-and-roots/#where-the-study-came-from), whose squares cannot even move.

**The segregation model** of [Thomas Schelling](/positioning/persons/s/schelling/) shows what one can learn in this way. Coins of two kinds lie on a board, and a coin moves if too few of its neighbours are of its own kind. If each wants at least half, there are soon large areas of one kind only, though each would have been content in a mixed one. One cannot read the whole off the wishes, he concluded ([1971](#schelling-1971)).

**The iterated prisoner's dilemma.** How can people come to cooperate if each would gain by cheating? [Robert Axelrod](/positioning/persons/a/axelrod/) let programs play a game of this kind against one another again and again. The winner, *tit for tat*, begins by cooperating and then does what the other did last. If the same two are likely to meet again, Axelrod concluded, cooperation needs nobody who enforces it ([1984](#axelrod-1984)). What was objected is told on [his page](/positioning/persons/a/axelrod/#criticism).

**Artificial societies** go a step further and let several things happen at once. In the *Sugarscape* of [Joshua Epstein and Robert Axtell](#epstein-1996) (1996) agents look for sugar, trade, move away and have children. Among other things there arise rich and poor, though all follow the same rules.

**Generative explanation.** What does such a model explain? "If you didn't grow it, you didn't explain it", says [Epstein](#epstein-2005) (2005): one understands a pattern if one can let it arise from plausible rules for the parts. The reverse does not hold. Several sets of rules may grow the same pattern, and so one that does is only a candidate. One therefore runs the model many times, changes its settings to see what the result depends on, and compares it with data. Whether this is explanation enough is told under [what computer models show](/positioning/subjects/c/complex-adaptive-systems/disputes-and-neighbours/#what-computer-models-show).

---

## Genetic algorithms

**The genetic algorithm.** In the models so far the rules are given. One can also let them evolve. [John Holland](/positioning/persons/h/holland/)'s *genetic algorithm* ([1975](#holland-1975)) begins with many attempts at a solution, each written as a row of signs. They are tested, and the better ones are crossed: two rows exchange parts (*crossover*). Now and then a sign is changed by chance (*mutation*). This is repeated over many generations.

**Building blocks.** Why should this work? Holland's answer is that short pieces of a row that do well spread, and are put together into larger ones. His *schema theorem* says how many rows can be expected to carry such a piece in the next generation.

**The Royal Road.** [Melanie Mitchell](/positioning/persons/m/mitchell/), Stephanie Forrest and Holland tested this on a problem made of nothing but such pieces, which they called the *Royal Road* ([1992](#mitchell-1992)). In later experiments a much simpler program, which changed one sign at a time and kept what did no harm, was about ten times faster ([1998](#mitchell-1998)). That a problem has building blocks is thus not enough, they concluded. When the genetic algorithm is the better method, and when not, is a question of its own. How it stands beside its relatives is told under [evolutionary computation](/positioning/subjects/e/evolution/evolutionary-computation/).

---

## Networks

**Who is connected with whom.** Often it matters less what the parts are than how they are connected. One then draws them as a *network* of points and lines, and asks how many lines a point has, and how many steps lead from one point to another.

**Small worlds.** Among people, one's friends often know one another. And yet a short chain of acquaintances leads to almost anybody. The two go together, as [Duncan Watts and Steven Strogatz](#watts-1998) (1998) showed: a few long lines in a net of close neighbours are enough to make all ways short. News and infections then travel fast.

**Scale-free networks** have a few points with very many lines. They come about, [Albert-László Barabási](/positioning/persons/b/barabasi/) and Réka Albert proposed, when a network grows and newcomers join those that already have many ([1999](#barabasi-1999)). Such a net bears it well if points fail by chance, but not if the few great ones are hit ([Réka Albert and others](#albert-2000), 2000). In real networks [Anna Broido and Aaron Clauset](#broido-2019) (2019) found them to be rare. The dispute is told on [Barabási's page](/positioning/persons/b/barabasi/#criticism).

**Adaptive networks.** An illness runs along the lines, and people who are afraid of it break off contacts. The net then changes what happens on it, and what happens changes the net ([Thilo Gross and Bernd Blasius](#gross-2008), 2008).

---

## Economics

**Complexity economics.** What has been studied in these ways? An economy was among the first. Economists usually ask in which state a market is at rest. [W. Brian Arthur](/positioning/persons/a/arthur/) asks how it gets anywhere at all. People act on their ideas of a situation, and by acting change the situation, so that they have to think again. An economy is for him always in the making ([1999](#arthur-1999)). For this reason early chances can count for much ([path dependence](/positioning/subjects/c/complex-adaptive-systems/ideas-and-roots/#how-history-counts)).

**The El Farol problem** shows the difficulty in miniature ([1994](#arthur-1994b)). A bar is pleasant if fewer than sixty of a hundred people come. If all expect it to be empty, all go, and if all expect it to be full, nobody goes. So there is no forecast that would be right for all. In Arthur's model each keeps several rules of thumb and uses the one that has lately worked best. On average about sixty come, though nobody has arranged it.

**An artificial stock market** follows the same thought. Traders in a computer learn by a genetic algorithm which rules pay. If they change their rules slowly, prices are those of the textbook. If they change them faster, there are small bubbles and crashes ([Arthur, Holland and others](#arthur-1997), 1997). The older and wider field is told under [evolution and economic change](/positioning/subjects/e/evolution/economic-change/).

---

## Biology and ecology

**Collective behaviour.** A single army ant can do very little. Half a million together hunt, build and move house as if they were one animal. For Mitchell this is the plainest case of a whole that can do what no part can, and she finds the same in the nerve cells of a brain and the cells of the immune system ([2014](#mitchell-2014)). How ants find a short way without a leader is told under [self-organisation](/positioning/subjects/c/complex-adaptive-systems/ideas-and-roots/#order-that-nobody-planned).

**Ecosystems.** Here the question is about connections, as with networks. It was long held that a rich ecosystem is a stable one. [Robert May](#may-1972) (1972) showed that in a system connected at random it is the other way round: the more parts and the more connections, the sooner it goes out of balance. So real ecosystems must be put together in a special way, or they must last without being stable. For [Simon Levin](#levin-1998) (1998) they have grown by adaptation from below, and one has to understand them from there.

**The adaptive cycle.** [C. S. Holling](/positioning/persons/h/holling/) studied how ecosystems last although they change ([1986](#holling-1986)). After a fire, quick plants take the free place. Then large trees grow slowly and store up what there is, and everything becomes tightly connected. Such a forest looks strong, but a storm or an insect can bring it down, and then it begins again, perhaps with something new. Growing, stiffening, breaking down and beginning again are for him one *adaptive cycle*. Whoever keeps it from every small disturbance, he warned, prepares a great one.

---

## Artificial life

**Life as it could be.** All the life that we know has one origin. So we cannot tell what belongs to every kind of life and what is chance. [Christopher Langton](/positioning/persons/l/langton/) therefore proposed to make systems that behave like living things, in programs, machines or chemicals, and called this *artificial life* ([1989](#langton-1989)). In the *Tierra* of [Tom Ray](#ray-1991) (1991) programs copy themselves and compete for time and memory. Among them there arose parasites that nobody had written in.

**Open-ended evolution.** Life on earth has gone on bringing forth new things. In the artificial worlds that [Mark Bedau](/positioning/persons/b/bedau/) and others examined it did not ([1997](#bedau-1997b)). How one could make one in which it does is for him a central question of the field ([2002](#bedau-2002b)). Whether such programs could be alive is told under [life as organisation](/positioning/subjects/l/life/life-as-organisation/#artificial-life).

---

## Organisations

**Managing without a plan.** If a firm is a complex adaptive system, no manager can lay down what it will do. What managers can do, for the organisation theorist [Philip Anderson](#anderson-philip-1999) (1999), is to shape the surroundings in which people find solutions by themselves. Whether a firm *is* such a system is told under [open questions](/positioning/subjects/c/complex-adaptive-systems/disputes-and-neighbours/#whether-an-organisation-is-a-complex-adaptive-system).

**The Cynefin framework** is meant to help managers see what they are dealing with ([Dave Snowden and Mary Boone](#snowden-2007), 2007). In a *complicated* case, such as an engine that will not start, an expert can find out what follows from what. In a *complex* one, such as a quarrel in a team, one can only try something carefully and see what happens. It is a mistake, they warn, to treat the second like the first.

---

## Epidemics and cities

**Epidemics.** An infection does not meet an average person. Some have many contacts and some few, and people change what they do when they hear of the illness. An agent-based model can take this into account. During the COVID-19 pandemic one was made for the health service in England, to find out how an app that warns contacts would have to work ([Robert Hinch and others](#hinch-2021), 2021).

**Traffic and homes.** In a city too each looks for their own best way and place, and out of it come jams and changing quarters that nobody wanted. Such models are therefore used for traffic ([Andreas Horni and others](#horni-2016), 2016), and for how people choose where to live ([Qingxu Huang and others](#huang-2014), 2014).

**Scaling.** One can also leave the single people out and compare whole cities. Many things about a city follow from its size alone. A city with twice as many people needs less than twice as much cable and road. But it has more than twice the income and the patents, found [Luís Bettencourt and others](#bettencourt-2007) (2007). In living bodies there are rules of the first kind too. For the second, which makes life in large cities faster, there is no counterpart in biology.

---

## References

- <span id="albert-2000"></span>**[Albert, Réka](https://en.wikipedia.org/wiki/R%C3%A9ka_Albert)**, Hawoong Jeong and [Albert-László Barabási](/positioning/persons/b/barabasi/) (2000). [Error and attack tolerance of complex networks](https://doi.org/10.1038/35019019). *Nature* 406(6794): 378–382.
- <span id="anderson-philip-1999"></span>**Anderson, Philip** (1999). [Perspective: complexity theory and organization science](https://doi.org/10.1287/orsc.10.3.216). *Organization Science* 10(3): 216–232.
- <span id="arthur-1994b"></span>**[Arthur, W. Brian](/positioning/persons/a/arthur/)** (1994). [Inductive reasoning and bounded rationality](https://sites.santafe.edu/~wbarthur/Papers/El_Farol.pdf). *American Economic Review* 84(2): 406–411.
- <span id="arthur-1997"></span>**[Arthur, W. Brian](/positioning/persons/a/arthur/)**, [John H. Holland](/positioning/persons/h/holland/), Blake LeBaron, [Richard Palmer](https://en.wikipedia.org/wiki/Richard_G._Palmer) and Paul Tayler (1997). [Asset pricing under endogenous expectations in an artificial stock market](https://doi.org/10.1201/9780429496639-2). In W. Brian Arthur, Steven N. Durlauf and David A. Lane (eds), *The Economy as an Evolving Complex System II*, 15–44. Reading, MA: Addison-Wesley (linked: the CRC Press reissue, 2018).
- <span id="arthur-1999"></span>**[Arthur, W. Brian](/positioning/persons/a/arthur/)** (1999). [Complexity and the economy](https://doi.org/10.1126/science.284.5411.107). *Science* 284(5411): 107–109.
- <span id="axelrod-1984"></span>**[Axelrod, Robert](/positioning/persons/a/axelrod/)** (1984). *The Evolution of Cooperation*. New York: Basic Books.
- <span id="barabasi-1999"></span>**[Barabási, Albert-László](/positioning/persons/b/barabasi/)** and [Réka Albert](https://en.wikipedia.org/wiki/R%C3%A9ka_Albert) (1999). [Emergence of scaling in random networks](https://doi.org/10.1126/science.286.5439.509). *Science* 286(5439): 509–512.
- <span id="bedau-1997b"></span>**[Bedau, Mark A.](/positioning/persons/b/bedau/)**, Emile Snyder, C. Titus Brown and [Norman H. Packard](https://en.wikipedia.org/wiki/Norman_Packard) (1997b). [A comparison of evolutionary activity in artificial evolving systems and in the biosphere](https://people.reed.edu/~mab/publications/papers/ecal97.pdf). In Phil Husbands and Inman Harvey (eds), *Fourth European Conference on Artificial Life*, 125–134. Cambridge, MA: MIT Press.
- <span id="bedau-2002b"></span>**[Bedau, Mark A.](/positioning/persons/b/bedau/)** (2002). [The scientific and philosophical scope of artificial life](https://doi.org/10.1162/002409402760181196). *Leonardo* 35(4): 395–400.
- <span id="bettencourt-2007"></span>**Bettencourt, Luís M. A.**, José Lobo, [Dirk Helbing](https://en.wikipedia.org/wiki/Dirk_Helbing), Christian Kühnert and [Geoffrey B. West](https://en.wikipedia.org/wiki/Geoffrey_West) (2007). [Growth, innovation, scaling, and the pace of life in cities](https://doi.org/10.1073/pnas.0610172104). *Proceedings of the National Academy of Sciences* 104(17): 7301–7306.
- <span id="broido-2019"></span>**Broido, Anna D.** and [Aaron Clauset](https://en.wikipedia.org/wiki/Aaron_Clauset) (2019). [Scale-free networks are rare](https://doi.org/10.1038/s41467-019-08746-5). *Nature Communications* 10: 1017.
- <span id="epstein-1996"></span>**[Epstein, Joshua M.](https://en.wikipedia.org/wiki/Joshua_M._Epstein)** and [Robert Axtell](https://en.wikipedia.org/wiki/Robert_Axtell) (1996). [*Growing Artificial Societies: Social Science from the Bottom Up*](https://doi.org/10.7551/mitpress/3374.001.0001). Cambridge, MA: MIT Press.
- <span id="epstein-2005"></span>**[Epstein, Joshua M.](https://en.wikipedia.org/wiki/Joshua_M._Epstein)** (2005). [Remarks on the foundations of agent-based generative social science](https://www.brookings.edu/wp-content/uploads/2016/06/CSED_wp41.pdf). CSED Working Paper 41. Washington, DC: Brookings Institution.
- <span id="gross-2008"></span>**Gross, Thilo** and Bernd Blasius (2008). [Adaptive coevolutionary networks: a review](https://doi.org/10.1098/rsif.2007.1229). *Journal of the Royal Society Interface* 5(20): 259–271.
- <span id="hinch-2021"></span>**Hinch, Robert**, and others (2021). [OpenABM-Covid19—An agent-based model for non-pharmaceutical interventions against COVID-19 including contact tracing](https://doi.org/10.1371/journal.pcbi.1009146). *PLOS Computational Biology* 17(7): e1009146.
- <span id="holland-1975"></span>**[Holland, John H.](/positioning/persons/h/holland/)** (1975). [*Adaptation in Natural and Artificial Systems*](https://doi.org/10.7551/mitpress/1090.001.0001). Ann Arbor: University of Michigan Press (linked: the MIT Press reissue, 1992).
- <span id="holling-1986"></span>**[Holling, C. S.](/positioning/persons/h/holling/)** (1986). [The resilience of terrestrial ecosystems: local surprise and global change](https://pure.iiasa.ac.at/id/eprint/2751/1/XB-86-703.pdf). In William C. Clark and R. E. Munn (eds), *Sustainable Development of the Biosphere*, 292–317. Cambridge: Cambridge University Press.
- <span id="horni-2016"></span>**Horni, Andreas**, Kai Nagel and Kay W. Axhausen (eds) (2016). [*The Multi-Agent Transport Simulation MATSim*](https://doi.org/10.5334/baw). London: Ubiquity Press.
- <span id="huang-2014"></span>**Huang, Qingxu**, Dawn C. Parker, Tatiana Filatova and Shipeng Sun (2014). [A review of urban residential choice models using agent-based modeling](https://doi.org/10.1068/b120043p). *Environment and Planning B: Planning and Design* 41(4): 661–689.
- <span id="langton-1989"></span>**[Langton, Christopher G.](/positioning/persons/l/langton/)** (ed.) (1989). *Artificial Life: The Proceedings of an Interdisciplinary Workshop on the Synthesis and Simulation of Living Systems* (Santa Fe Institute Studies in the Sciences of Complexity 6). Redwood City, CA: Addison-Wesley.
- <span id="levin-1998"></span>**[Levin, Simon A.](https://en.wikipedia.org/wiki/Simon_A._Levin)** (1998). [Ecosystems and the biosphere as complex adaptive systems](https://doi.org/10.1007/s100219900037). *Ecosystems* 1(5): 431–436.
- <span id="may-1972"></span>**[May, Robert M.](https://en.wikipedia.org/wiki/Robert_May,_Baron_May_of_Oxford)** (1972). [Will a large complex system be stable?](https://doi.org/10.1038/238413a0) *Nature* 238(5364): 413–414.
- <span id="mitchell-1992"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)**, [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) and [John H. Holland](/positioning/persons/h/holland/) (1992). The royal road for genetic algorithms: fitness landscapes and GA performance. In Francisco J. Varela and Paul Bourgine (eds), *Toward a Practice of Autonomous Systems: Proceedings of the First European Conference on Artificial Life*, 245–254. Cambridge, MA: MIT Press.
- <span id="mitchell-1998"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)** and [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) (1998). [Fitness landscapes: Royal Road functions](https://melaniemitchell.me/PapersContent/handbook-of-ec-rr.pdf). In *Handbook of Evolutionary Computation*.
- <span id="mitchell-2014"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)** (2014). [How can the study of complexity transform our understanding of the world?](https://melaniemitchell.me/EssaysContent/MitchellBigQuestionsEssay.pdf) *Big Questions Online*.
- <span id="ray-1991"></span>**[Ray, Thomas S.](https://en.wikipedia.org/wiki/Thomas_S._Ray)** (1991). [An approach to the synthesis of life](https://tomray.me/pubs/alife2/Ray1991AnApproachToTheSynthesisOfLife.pdf). In Christopher G. Langton, Charles Taylor, J. Doyne Farmer and Steen Rasmussen (eds), *Artificial Life II* (Santa Fe Institute Studies in the Sciences of Complexity 10), 371–408. Redwood City, CA: Addison-Wesley.
- <span id="schelling-1971"></span>**[Schelling, Thomas C.](/positioning/persons/s/schelling/)** (1971). [Dynamic models of segregation](https://doi.org/10.1080/0022250X.1971.9989794). *Journal of Mathematical Sociology* 1(2): 143–186.
- <span id="snowden-2007"></span>**[Snowden, David J.](https://en.wikipedia.org/wiki/Dave_Snowden)** and Mary E. Boone (2007). [A leader's framework for decision making](https://hbr.org/2007/11/a-leaders-framework-for-decision-making). *Harvard Business Review* 85(11): 68–76.
- <span id="watts-1998"></span>**[Watts, Duncan J.](https://en.wikipedia.org/wiki/Duncan_J._Watts)** and [Steven H. Strogatz](https://en.wikipedia.org/wiki/Steven_Strogatz) (1998). [Collective dynamics of 'small-world' networks](https://doi.org/10.1038/30918). *Nature* 393(6684): 440–442.
