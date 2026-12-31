---
layout: default
lastmod: 2026-12-31
title: "Evolutionary Computation"
description: "Evolutionary computation: programs that vary solutions and keep the better ones, four ways of doing it, what it can and cannot do, and artificial life."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Evolution](/positioning/subjects/e/evolution/) > Evolutionary computation

# Evolutionary Computation

In 2006 three small satellites went into space with an antenna that looked like a bent paper clip. No engineer had drawn it. A program had made many random shapes, kept those that worked best, changed them a little, and gone on like this ([Gregory Hornby and others](#hornby-2011), 2011). *Evolutionary computation* is the name for programs that search in this way. It is a tool for engineers, and it is also a way of asking what evolution can do.

---

## Selection by design

**Vary, test, keep.** One starts with a number of possible solutions and gives each a mark. The better ones are kept, copied with small changes, and marked again. What counts as better is laid down in the *fitness function*. In nature nobody sets marks. Here the designer does, and also decides how much is changed and how solutions are combined.

**Turing's child machine.** Instead of writing a program that thinks like a grown person, one could begin with one like a child's mind and teach it, proposed [Alan Turing](/positioning/persons/t/turing/) ([1950](#turing-1950)). The structure of this machine would be what is inherited, changes to it would be the mutations, and the judgement of the experimenter would be the selection. He hoped that this would go faster than in nature.

---

## Four ways of doing it

The methods arose apart from each other between about 1960 and 1990, and differ in what they change.

**Evolution strategies.** In Berlin in 1964 [Ingo Rechenberg](#rechenberg-1973) and Hans-Paul Schwefel put a jointed plate into a wind tunnel. They changed its angles at random and kept what lowered the drag. Here one changes numbers, and the size of the changes follows how often they succeed ([Beyer and Schwefel](#beyer-2002), 2002).

**Genetic algorithms.** [John Holland](/positioning/persons/h/holland/) ([1975](#holland-1975)) wrote solutions as strings of signs, like genes, and let two good ones exchange parts, as parents do in their children. In his view good short pieces gather in this way. How it works, and what was found when this was tested, is told under [complex adaptive systems](/positioning/subjects/c/complex-adaptive-systems/methods-and-uses/#genetic-algorithms).

**Evolutionary and genetic programming.** One need not stop at numbers or strings. [Lawrence Fogel and others](#fogel-1966) (1966) changed simple machines that had to foretell the next sign in a row, and kept those that foretold best (*evolutionary programming*). [John Koza](#koza-1992) (1992) let computer programs exchange parts with each other, so that nobody has to write the one that is wanted (*genetic programming*).

---

## What it can and cannot do

**No free lunch.** Is this the best way to search? Over all possible problems no method is better than any other, not even than blind guessing, showed [David Wolpert](/positioning/persons/w/wolpert/) and William Macready ([1997](#wolpert-1997)). What it gains on some it loses on others. So one needs a reason why a method suits the problem at hand.

**Unintended solutions.** Creatures in a computer were rewarded for getting far quickly. They grew very tall and fell over. A program that was to repair a sorting routine returned an empty list, since this is never out of order. Evolution does what the fitness function says, and not what its author meant ([Joel Lehman and others](#lehman-2020), 2020).

**Novelty search.** A search that takes only what is better at once can get stuck on a small hill and never reach the high one (*local optimum*). In a maze the straight way to the goal may be a dead end. [Lehman and Kenneth Stanley](#lehman-2011) (2011) did not reward coming nearer at all, but only doing something new. In a maze, and for robots that learn to walk, this led to the goal more often.

---

## Evolution in the computer

**Digital organisms.** One can also leave out the goal and let programs copy themselves and compete for room. This belongs to *artificial life*. In *Tierra*, the world of [Thomas Ray](#ray-1991) (1991), short programs soon appeared that could not copy themselves and used the code of others, as parasites do. In another, called Avida, programs came to do a difficult task by building on simpler ones that had also paid, and some harmful changes proved to be steps on the way ([Richard Lenski and others](#lenski-2003), 2003).

**Open-ended evolution.** Variation, success and heredity are all there, and by [these conditions](/positioning/subjects/e/evolution/the-criterion/) it is Darwinian evolution. But programs of this kind mostly come to a standstill, while life goes on inventing. What they lack is an open question ([Norman Packard and others](#packard-2019), 2019; more under [complex adaptive systems](/positioning/subjects/c/complex-adaptive-systems/methods-and-uses/#artificial-life)).

---

## References

- <span id="beyer-2002"></span>**Beyer, Hans-Georg** and Hans-Paul Schwefel (2002). [Evolution strategies: a comprehensive introduction](https://doi.org/10.1023/A:1015059928466). *Natural Computing* 1(1): 3–52.
- <span id="fogel-1966"></span>**[Fogel, Lawrence J.](https://en.wikipedia.org/wiki/Lawrence_J._Fogel)**, A. J. Owens and M. J. Walsh (1966). *Artificial Intelligence through Simulated Evolution*. New York: Wiley.
- <span id="holland-1975"></span>**[Holland, John H.](/positioning/persons/h/holland/)** (1975). [*Adaptation in Natural and Artificial Systems*](https://doi.org/10.7551/mitpress/1090.001.0001). Ann Arbor: University of Michigan Press (linked: the MIT Press reissue, 1992).
- <span id="hornby-2011"></span>**Hornby, Gregory S.**, Jason D. Lohn and Derek S. Linden (2011). [Computer-automated evolution of an X-band antenna for NASA's Space Technology 5 mission](https://doi.org/10.1162/evco_a_00005). *Evolutionary Computation* 19(1): 1–23.
- <span id="koza-1992"></span>**Koza, John R.** (1992). *Genetic Programming: On the Programming of Computers by Means of Natural Selection*. Cambridge, MA: MIT Press.
- <span id="lehman-2011"></span>**Lehman, Joel** and Kenneth O. Stanley (2011). [Abandoning objectives: evolution through the search for novelty alone](https://doi.org/10.1162/evco_a_00025). *Evolutionary Computation* 19(2): 189–223.
- <span id="lehman-2020"></span>**Lehman, Joel**, Jeff Clune, Dusan Misevic and others (2020). [The surprising creativity of digital evolution](https://doi.org/10.1162/artl_a_00319). *Artificial Life* 26(2): 274–306.
- <span id="lenski-2003"></span>**[Lenski, Richard E.](https://en.wikipedia.org/wiki/Richard_Lenski)**, Charles Ofria, Robert T. Pennock and Christoph Adami (2003). [The evolutionary origin of complex features](https://doi.org/10.1038/nature01568). *Nature* 423(6936): 139–144.
- <span id="packard-2019"></span>**Packard, Norman** and others (2019). [An overview of open-ended evolution](https://doi.org/10.1162/artl_a_00291). *Artificial Life* 25(2): 93–103.
- <span id="ray-1991"></span>**[Ray, Thomas S.](https://en.wikipedia.org/wiki/Thomas_S._Ray)** (1991). [An approach to the synthesis of life](https://tomray.me/pubs/alife2/Ray1991AnApproachToTheSynthesisOfLife.pdf). In Christopher G. Langton, Charles Taylor, J. Doyne Farmer and Steen Rasmussen (eds), *Artificial Life II* (Santa Fe Institute Studies in the Sciences of Complexity 10), 371–408. Redwood City, CA: Addison-Wesley.
- <span id="rechenberg-1973"></span>**Rechenberg, Ingo** (1973). *Evolutionsstrategie: Optimierung technischer Systeme nach Prinzipien der biologischen Evolution*. Stuttgart: Frommann-Holzboog.
- <span id="turing-1950"></span>**[Turing, Alan M.](/positioning/persons/t/turing/)** (1950). [Computing machinery and intelligence](https://doi.org/10.1093/mind/LIX.236.433). *Mind* 59(236): 433–460.
- <span id="wolpert-1997"></span>**[Wolpert, David H.](/positioning/persons/w/wolpert/)** and William G. Macready (1997). [No free lunch theorems for optimization](https://doi.org/10.1109/4235.585893). *IEEE Transactions on Evolutionary Computation* 1(1): 67–82.
