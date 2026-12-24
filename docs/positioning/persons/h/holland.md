---
layout: default
lastmod: 2026-12-24
title: "John Holland (1929–2015)"
description: "John Holland, computer scientist: genetic algorithms, building blocks, classifier systems, internal models, complex adaptive systems and emergence."
summary: 'John Holland was the American computer scientist who developed the *genetic algorithm*, a way of finding solutions by evolution. Many designs, written as rows of signs, are tested, and the better ones are crossed with each other, so that good parts, the *building blocks*, spread and are put together. He looked for one theory of everything that adapts, from the immune system to the economy. Such *complex adaptive systems* consist of many agents that adapt to one another and form patterns that none of them planned. *Emergence* is for him compatible with reduction.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Holland

# John Holland (1929–2015)

{% include person-summary.html %}

[Holland](https://www.santafe.edu/news/item/in-memoriam-john-holland/) was born in 1929. He studied at MIT, and in the 1950s worked at IBM on a computer model of how nerve cells learn. His doctorate at the University of Michigan in 1959 was one of the first in computer science. He taught there for more than fifty years, both psychology and computer science, and also worked at the Santa Fe Institute. He looked for one theory of how systems of many kinds adapt ([Forrest and Mitchell](#forrest-2016)). With [Robert Axelrod](/positioning/persons/a/axelrod/), Arthur Burks and Michael Cohen he formed the *BACH group* at Michigan, which met from the 1980s to discuss adaptation. He died in Ann Arbor in 2015.

---

## Genetic algorithms

**The genetic algorithm** ([*Adaptation in Natural and Artificial Systems*](#holland-1975), 1975) looks for good solutions by evolution. Suppose that a turbine is to be designed, with more than a hundred quantities to be chosen, each of which depends on others. Nobody can try everything. Many designs, together a *population*, are written down, each as a row of ones and zeros, and tested. How well a design does is its *fitness*. The better ones are crossed: two rows are cut at the same place and exchange their ends (*crossover*). Now and then a single sign is changed (*mutation*). The new rows are tested in their turn. Others had imitated evolution by small random changes. For Holland the progress comes mainly from crossing ([1992](#holland-1992)). The method is now one of several in [evolutionary computation](/positioning/subjects/e/evolution/evolutionary-computation/).

**The schema theorem.** A *schema* is a pattern of signs at some places of a row, with the other places left open. The theorem says how many rows can be expected to carry a schema in the next generation: more, if those that carry it do better than the average, and fewer, if crossing or mutation tends to break it ([2012b](#holland-2012b)).

**Building blocks** are short pieces of a row that make the designs carrying them better. When rows are crossed no whole row is handed down, but short pieces are seldom cut through ([2012b](#holland-2012b)). That good ones spread and are put together into larger ones is the *building-block hypothesis* ([Mitchell and others](#mitchell-1993b)).

**Implicit parallelism.** Each row contains very many schemata. Whoever tests a few thousand rows therefore tests a far larger number of schemata at the same time ([1992](#holland-1992)).

**Exploration and exploitation.** Every system that adapts has to balance trying out what is new (*exploration*) and using what works (*exploitation*). A chess player who only uses the opening that works is unlikely to find a better one ([1992](#holland-1992)). One who only tries out new ones gets nothing from what he has found ([Forrest and Mitchell](#forrest-2016)).

---

## Learning

**Classifier systems.** A mind or a program can be seen as many rules of the form *if this, then that*. They need not agree. They compete, those that lead to success become stronger, and new rules are bred from the strong ones by a genetic algorithm ([1978](#holland-1978)). Such a system can deal with what it has never met, because some of its rules will fit. With three colleagues Holland applied this to how people learn ([*Induction*](#holland-1986), 1986).

**The bucket brigade** passes reward back to the rules that prepared a success. In chess many moves prepare the one that wins, and only the last brings success ([1992](#holland-1992)). Each rule therefore passes on a part of what it has earned to the rules that made its success possible ([Forrest and Mitchell](#forrest-2016)).

**Internal models.** Rules for what follows on what are a picture of the world, with which a system can be prepared for what is to come. A person who thinks ahead has such an *internal model*. So has a bacterium that swims to where there is more food, without knowing it ([*Hidden Order*](#holland-1995), 1995).

---

## Complex adaptive systems

**Adaptive agents and complex adaptive systems.** An *agent* is adaptive if it behaves so as to do better over time, by some measure such as payoff or fitness. A [complex adaptive system](/positioning/subjects/c/complex-adaptive-systems/) consists of many such agents, each of which is part of the surroundings of the others ([1991](#holland-1991), with John Miller). A market is one, and so are a forest and the immune system. From what the agents do a behaviour of the whole arises that can be described without knowing each of them in detail. Such a system does not come to rest.

**Tags and aggregation.** Agents carry marks, or *tags*, by which they recognise each other. They form groups, and the groups form larger ones. People come and go, and yet the economy remains ([*Hidden Order*](#holland-1995)).

**Echo** is a small world in the computer in which creatures with such tags fight, trade and mate. It was meant as a thought experiment and not as a prediction ([*Hidden Order*](#holland-1995)).

**The artificial stock market** is a model, built with [W. Brian Arthur](/positioning/persons/a/arthur/) and others, in which traders use rules that compete as in a classifier system ([1997](#arthur-1997)).

**Signals and boundaries.** Cells, ecosystems and markets are made of layers of boundaries, across which signals pass. Whoever wants to steer them has to understand how these arose ([2012a](#holland-2012)).

---

## Emergence

**Emergence from rules.** *Emergent*, for Holland, are lasting patterns that arise from a few rules and cannot be found by adding up the parts. Chess has only a few rules, and nobody can count the games that follow from them. In these games certain patterns return again and again, such as the pin or the gambit. They never break a rule, but one does not find them by adding up how each piece may move ([2007](#holland-2007)).

**Emergence and reduction.** For Holland emergence is almost the reverse side of reduction. One looks for a few simple rules from which the whole comes about. When the patterns last, they can often be described by simpler laws of their own, one level higher ([*Emergence*](#holland-1998), 1998).

---

## Criticism

**The Royal Road.** Melanie Mitchell, Stephanie Forrest and Holland tested whether building blocks do the work. They made up a problem that consists of nothing but building blocks, in which the genetic algorithm should be at its best ([1992](#mitchell-1992)). In later experiments a much simpler program (*hill climbing*), which changed one sign at a time and kept what did no harm, was about ten times faster. When a good piece spreads, the useless signs next to it are carried along (*hitchhiking*), and good pieces elsewhere are lost ([1993](#mitchell-1993b)). How far real systems follow Holland's principles is still disputed ([Forrest and Mitchell](#forrest-2016)).

**What Echo shows.** [Richard Smith and Mark Bedau](#smith-2000) (2000) ran Echo and found no groups that formed larger groups. Tags and models were there only because they had been built in. They conclude that the theory is not yet well understood, and not that it is wrong.

**What is emergent.** [Cosma Shalizi](#shalizi-1998) (1998) finds in Holland's *Emergence* no definition of the word, as Holland himself admits, and no way to find the right description of the higher level among all that are possible.

---

## References

- <span id="arthur-1997"></span>**Arthur, W. Brian**, John H. Holland, Blake LeBaron, [Richard Palmer](https://en.wikipedia.org/wiki/Richard_G._Palmer) and Paul Tayler (1997). [Asset pricing under endogenous expectations in an artificial stock market](https://doi.org/10.1201/9780429496639-2). In W. Brian Arthur, Steven N. Durlauf and David A. Lane (eds), *The Economy as an Evolving Complex System II*, 15–44. Reading, MA: Addison-Wesley (linked: the CRC Press reissue, 2018).
- <span id="forrest-2016"></span>**[Forrest, Stephanie](https://en.wikipedia.org/wiki/Stephanie_Forrest)** and [Melanie Mitchell](/positioning/persons/m/mitchell/) (2016). [Adaptive computation: the multidisciplinary legacy of John H. Holland](https://doi.org/10.1145/2964342). *Communications of the ACM* 59(8): 58–63.
- <span id="holland-1975"></span>**Holland, John H.** (1975). [*Adaptation in Natural and Artificial Systems*](https://doi.org/10.7551/mitpress/1090.001.0001). Ann Arbor: University of Michigan Press (linked: the MIT Press reissue, 1992).
- <span id="holland-1978"></span>**Holland, John H.** and Judith S. Reitman (1978). [Cognitive systems based on adaptive algorithms](https://doi.org/10.1016/B978-0-12-737550-2.50020-8). In *Pattern-Directed Inference Systems*, 313–329. Academic Press.
- <span id="holland-1986"></span>**Holland, John H.**, [Keith J. Holyoak](https://en.wikipedia.org/wiki/Keith_Holyoak), [Richard E. Nisbett](https://en.wikipedia.org/wiki/Richard_E._Nisbett) and [Paul R. Thagard](https://en.wikipedia.org/wiki/Paul_Thagard) (1986). [*Induction: Processes of Inference, Learning, and Discovery*](https://doi.org/10.7551/mitpress/3729.001.0001). Cambridge, MA: MIT Press.
- <span id="holland-1991"></span>**Holland, John H.** and John H. Miller (1991). [Artificial adaptive agents in economic theory](https://jhmsfi.github.io/papers/aaa.pdf). *American Economic Review* 81(2): 365–370.
- <span id="holland-1992"></span>**Holland, John H.** (1992). [Genetic algorithms](https://doi.org/10.1038/scientificamerican0792-66). *Scientific American* 267(1): 66–72.
- <span id="holland-1995"></span>**Holland, John H.** (1995). *Hidden Order: How Adaptation Builds Complexity*. Reading, MA: Addison-Wesley.
- <span id="holland-1998"></span>**Holland, John H.** (1998). *Emergence: From Chaos to Order*. Reading, MA: Addison-Wesley.
- <span id="holland-2007"></span>**Holland, John H.** (2007). [Emergence: questions and answers](https://www.pbs.org/wgbh/nova/article/holland-emergence). *NOVA*, PBS.
- <span id="holland-2012"></span>**Holland, John H.** (2012a). [*Signals and Boundaries: Building Blocks for Complex Adaptive Systems*](https://doi.org/10.7551/mitpress/9412.001.0001). Cambridge, MA: MIT Press.
- <span id="holland-2012b"></span>**Holland, John H.** (2012b). [Genetic algorithms](http://www.scholarpedia.org/article/Genetic_algorithms). *Scholarpedia* 7(12): 1482.
- <span id="mitchell-1992"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)**, [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) and John H. Holland (1992). The royal road for genetic algorithms: fitness landscapes and GA performance. In Francisco J. Varela and Paul Bourgine (eds), *Toward a Practice of Autonomous Systems: Proceedings of the First European Conference on Artificial Life*, 245–254. Cambridge, MA: MIT Press.
- <span id="mitchell-1993b"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)**, John H. Holland and [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) (1993). [When will a genetic algorithm outperform hill climbing?](https://proceedings.neurips.cc/paper/1993/file/ab88b15733f543179858600245108dd8-Paper.pdf) *Advances in Neural Information Processing Systems* 6.
- <span id="shalizi-1998"></span>**[Shalizi, Cosma](https://en.wikipedia.org/wiki/Cosma_Shalizi)** (1998). [Review of *Emergence: From Chaos to Order*](https://bactra.org/reviews/holland-on-emergence/). *The Bactra Review*.
- <span id="smith-2000"></span>**Smith, Richard M.** and [Mark A. Bedau](/positioning/persons/b/bedau/) (2000). [Is Echo a complex adaptive system?](https://doi.org/10.1162/106365600568248) *Evolutionary Computation* 8(4): 419–442.
