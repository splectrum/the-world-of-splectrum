---
layout: default
lastmod: 2026-12-30
title: "Christopher Langton (c. 1948–)"
description: "Christopher Langton, computer scientist: artificial life, life as organisation, self-reproducing loops, the λ parameter and the edge of chaos."
summary: "Christopher Langton is an American computer scientist who gave artificial life its name and its programme: to study life by making systems that behave like it."
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Langton

# Christopher Langton (c. 1948–)

{% include person-summary.html %}

[Langton](https://en.wikipedia.org/wiki/Christopher_Langton) was born in 1948 or 1949. During the war in Vietnam he refused military service and worked in a hospital in Boston instead, where he came to program computers. He took his doctorate at the University of Michigan. He worked at Los Alamos and at the Santa Fe Institute, where he led the programme on artificial life, and was editor of the journal *Artificial Life*.

---

## Artificial life

**Artificial life** is the study of life by making systems that behave like it, in programs, machines or chemicals. All the life that we know has a single origin, Langton argues, and one cannot learn from one example what belongs to every kind of life and what is chance. Biology studies life as we know it, and artificial life is to study "life-as-it-could-be" ([1989](#langton-1989)). The name is his. In September 1987 he called together the first workshop, at Los Alamos, and with it the study became a field of research.

**Life as organisation.** Artificial life views life, he writes, "as a property of the organization of matter, rather than a property of the matter which is so organized" ([1989](#langton-1989)). If the organisation is right, it does not matter what it is made of, and a computer could carry it too ([Kelly](#kelly-1994)). Other accounts of this kind are told under [life as organisation](/positioning/subjects/l/life/life-as-organisation/).

**Strong artificial life** is the later name for the claim that such a system can really be alive ([Mariscal](#mariscal-2026)). Langton had stated it in [1986](#langton-1986). He wanted models "so life-like that they cease to be models of life and become examples of life themselves" (quoted by [Jean-Philippe Rennard](#rennard-2004)).

**Emergence** is for him the key concept of the field: the order of a whole that comes about from simple parts acting on their neighbours. On a screen Craig Reynolds let birds fly by a few rules about the birds next to them, and a flock appeared. The birds are not real, says Langton, but the flock is ([Kelly](#kelly-1994)). The order of the whole then acts on the parts again, as the order of an ant colony acts on the ants, though there is nothing in the colony except ants ([1995](#langton-1995)).

---

## Self-reproduction

**Langton's loops** are small patterns that make copies of themselves ([1984](#langton-1984)). They live in a *cellular automaton*, a sheet of squares, each in one of a few states, which all change at every step by the same rule, according to the states of their neighbours. [John von Neumann](/positioning/persons/v/von-neumann/) had shown how a pattern in such a world can reproduce itself ([1966](#von-neumann-1966)). Von Neumann's pattern was huge, because it could build any other pattern as well, and E. F. Codd had made it simpler. Langton asked only that the pattern should be able to copy itself. Its instructions run round in the loop and let it put out an arm, which turns corners until it closes and becomes a second loop.

**What counts as self-reproduction.** For Langton a pattern reproduces itself only if its instructions are used in two ways ([1984](#langton-1984)). They are carried out, and so the daughter is built. And they are copied without being read, and so the daughter has them as well. A growing crystal does not do this, and living cells do it with their DNA. The daughters are all alike, so that nothing evolves in Langton's world. In Hiroki Sayama's *evoloops* of 1999 something does ([Sayama and Nehaniv](#sayama-2024)).

**Langton's ant** is a point that walks over a sheet of squares, each of which is in one of two states ([1986](#langton-1986)). On a square of the one kind it turns left, on one of the other kind right. It changes the state of the square and goes one step on. On an empty sheet it first draws figures that are nearly symmetrical, and then wanders for some ten thousand steps as if by chance. After that it suddenly begins to build a straight road, and does so for ever ([Gajardo and others](#gajardo-2002)).

---

## The edge of chaos

**The λ parameter** is a number that tells how lively a rule is. The rule of a cellular automaton lists the next state of a square for every possible set of neighbours. λ is the share of these entries that lead to something other than the resting state ([1990](#langton-1990)). If it is raised step by step, what one sees changes on average from frozen through repeating to disorder. [Stephen Wolfram](/positioning/persons/w/wolfram/) ([1984](#wolfram-1984)) had sorted the behaviour of cellular automata into four classes. The first two are uniform or repeat, and the third is chaotic. The fourth, in which figures last long and move about, lies for Langton in the narrow stretch between.

**The edge of chaos** is the narrow stretch between order and disorder. There, Langton supposes, computing can come about by itself, and life may have begun there. To compute, a system must be able to keep something, to pass it on and to change it. Where all is frozen nothing can be passed on, and where all is disorder nothing can be kept.

**A conjecture.** Langton compares the stretch to a *phase transition*, the point at which matter goes over from solid to fluid. He calls the thought "only a conjecture", and λ "not necessarily the best parameter" ([1990](#langton-1990)). [Norman Packard](#packard-1988) had used the name before him, in 1988, and [Stuart Kauffman](/positioning/persons/k/kauffman/) had found a like transition in his networks. How far the idea has gone is told under [complex adaptive systems](/positioning/subjects/c/complex-adaptive-systems/disputes-and-neighbours/#the-edge-of-chaos-and-self-organized-criticality).

---

## Criticism

**The repeated experiment.** Packard had let rules evolve to solve a task, and reported that the good ones came to lie at the edge of chaos. [Melanie Mitchell, James Crutchfield and Peter Hraber](#mitchell-1993c) (1993) repeated the experiment, and their rules did not. Which rules are good depends on the task, they found. The general conjecture is not disproved by this, they say, but it has not been stated exactly enough to be tested. The experiment is told on [Mitchell's page](/positioning/persons/m/mitchell/).

**Metabolism.** A living thing builds and maintains itself, and for this it takes in energy and budgets it (*metabolism*), objects [Margaret Boden](#boden-1999) (1999) to strong artificial life. A creature on a screen does not do so, even if the screen shows it eating. There can therefore be models of life in a computer, but no life, Boden concludes.

**The pattern and its history.** For Langton the pattern is the thing itself. [Francisco Varela](/positioning/persons/v/varela/) disagrees (in Brockman's *The Third Culture*, [1995](#langton-1995)). A living being is always in a certain place and has a certain history, and these cannot be taken away from it.

---

## References

- <span id="boden-1999"></span>**[Boden, Margaret A.](https://en.wikipedia.org/wiki/Margaret_Boden)** (1999). [Is metabolism necessary?](https://doi.org/10.1093/bjps/50.2.231) *British Journal for the Philosophy of Science* 50(2): 231–248.
- <span id="gajardo-2002"></span>**Gajardo, Anahí**, Andrés Moreira and [Eric Goles](https://en.wikipedia.org/wiki/Eric_Goles) (2002). [Complexity of Langton's ant](https://arxiv.org/abs/nlin/0306022). *Discrete Applied Mathematics* 117(1–3): 41–50.
- <span id="kelly-1994"></span>**[Kelly, Kevin](https://en.wikipedia.org/wiki/Kevin_Kelly_%28editor%29)** (1994). [*Out of Control*](https://kk.org/mt-files/outofcontrol/ch17-f.html), ch. 17. Reading, MA: Addison-Wesley.
- <span id="langton-1984"></span>**Langton, Christopher G.** (1984). [Self-reproduction in cellular automata](https://doi.org/10.1016/0167-2789%2884%2990256-2). *Physica D: Nonlinear Phenomena* 10(1–2): 135–144.
- <span id="langton-1986"></span>**Langton, Christopher G.** (1986). [Studying artificial life with cellular automata](https://doi.org/10.1016/0167-2789%2886%2990237-X). *Physica D: Nonlinear Phenomena* 22(1–3): 120–149.
- <span id="langton-1989"></span>**Langton, Christopher G.** (ed.) (1989). *Artificial Life: The Proceedings of an Interdisciplinary Workshop on the Synthesis and Simulation of Living Systems* (Santa Fe Institute Studies in the Sciences of Complexity 6). Redwood City, CA: Addison-Wesley. Quoted from [Wikiquote](https://en.wikiquote.org/wiki/Christopher_Langton).
- <span id="langton-1990"></span>**Langton, Christopher G.** (1990). [Computation at the edge of chaos: phase transitions and emergent computation](https://doi.org/10.1016/0167-2789%2890%2990064-V). *Physica D: Nonlinear Phenomena* 42(1–3): 12–37.
- <span id="langton-1995"></span>**Langton, Christopher G.** (1995). [A dynamical pattern](https://edge.org/node/21010). In John Brockman, *The Third Culture: Beyond the Scientific Revolution*. New York: Simon & Schuster.
- <span id="mariscal-2026"></span>**Mariscal, Carlos** (2026). [Life](https://plato.stanford.edu/entries/life/). *Stanford Encyclopedia of Philosophy* (first published 30 November 2021; substantive revision 23 January 2026).
- <span id="mitchell-1993c"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)**, [James P. Crutchfield](https://en.wikipedia.org/wiki/James_P._Crutchfield) and Peter T. Hraber (1993). [Dynamics, computation, and the "edge of chaos": a re-examination](https://arxiv.org/abs/adap-org/9306003). arXiv: adap-org/9306003.
- <span id="packard-1988"></span>**[Packard, Norman H.](https://en.wikipedia.org/wiki/Norman_Packard)** (1988). Adaptation toward the edge of chaos. In J. A. S. Kelso, A. J. Mandell and M. F. Shlesinger (eds), *Dynamic Patterns in Complex Systems*, 293–301. Singapore: World Scientific.
- <span id="rennard-2004"></span>**Rennard, Jean-Philippe** (2004). [Perspectives for strong artificial life](https://arxiv.org/abs/cs/0502060). In L. N. de Castro and F. J. Von Zuben (eds), *Recent Developments in Biologically Inspired Computing*. Hershey: Idea Group.
- <span id="sayama-2024"></span>**Sayama, Hiroki** and Chrystopher L. Nehaniv (2024). [Self-reproduction and evolution in cellular automata: 25 years after evoloops](https://arxiv.org/abs/2402.03961). *Artificial Life* 31(1): 81–95.
- <span id="von-neumann-1966"></span>**[von Neumann, John](/positioning/persons/v/von-neumann/)** (1966). [*Theory of Self-Reproducing Automata*](https://archive.org/details/theoryofselfrepr00vonn_0), ed. [Arthur W. Burks](https://en.wikipedia.org/wiki/Arthur_Burks). Urbana: University of Illinois Press.
- <span id="wolfram-1984"></span>**[Wolfram, Stephen](/positioning/persons/w/wolfram/)** (1984). [Universality and complexity in cellular automata](https://doi.org/10.1016/0167-2789%2884%2990245-8). *Physica D: Nonlinear Phenomena* 10(1–2): 1–35.
