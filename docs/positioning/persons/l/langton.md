---
layout: default
lastmod: 2026-12-23
title: "Christopher Langton (1948–)"
description: "Christopher Langton, computer scientist: a loop that copies itself, life as it could be, the narrow stretch between order and disorder."
summary: 'A computer scientist who founded artificial life, the study of life-as-it-could-be, organising its first workshop at Los Alamos in 1987. Known for the λ parameter in cellular automata, with Norman Packard for the edge of chaos, and for Langton''s self-reproducing loops.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Langton

# Christopher Langton (1948–)

[Christopher Langton](https://www.edge.org/memberbio/christopher_g_langton), the computer scientist who gave artificial life its name and its programme, was born in 1948. During the war in Vietnam he refused military service and worked in a hospital in Boston instead, where he came to program the computers. He took his doctorate at the University of Michigan in 1991. He worked at Los Alamos and at the Santa Fe Institute, where he led the programme on artificial life. He called together the first meeting on it in 1987, and was editor of the journal *Artificial Life*.

---

## It can move

At the hospital there was an old computer that was to be replaced. But the programs ran only on the old one. So Langton wrote a program that made the new machine behave like the old. Now everything ran as before. What counted was not the machine, he told [Kevin Kelly](#kelly-1994), but what went on in it, and this could move from one machine to another. If so, could life also move, from carbon to something else?

---

## The loop

Take a large sheet of squares. Each square is in one of a few states. At every tick it looks at its neighbours, and then changes by a rule that is the same for all. This is a *cellular automaton*. [John von Neumann](/positioning/persons/v/von-neumann/) had worked on one, left unfinished, in which a pattern makes a copy of itself. It was huge, for it could build other things as well. Langton asked for less. It need only copy itself.

What he found in [1984](#langton-1984) looks on the screen like a small blue Q. The instructions run round and round in it. They are only 94 signs long. They let it put out an arm, which goes round corners until it closes, and then there are two.

Is this more than a crystal that grows? Langton named a condition ([Hiroki Sayama and Chrystopher Nehaniv](#sayama-2024) explain it). The instructions must be used twice. They are carried out, and then the daughter is built. And they are copied without being read, and then the daughter has them too. Von Neumann had seen that it must be so. Later it was found that living cells do it with their DNA. One thing is missing in the loop. All the daughters are alike, and so nothing evolves.

---

## Life as it could be

All the life we know has a single origin. One cannot learn from one example what belongs to every kind of life and what is chance. So one must make others, wrote Langton in [1989](#langton-1989). Biology looks at life as we know it. *Artificial life* asks about "life-as-it-could-be" (quoted at [Wikiquote](https://en.wikiquote.org/wiki/Christopher_Langton)).

Behind this is a certain idea of what life is. It is not a kind of stuff, but a way in which stuff is ordered. If the order is right, it does not matter what it is made of. In [1986](#langton-1986) he said what this leads to: "We would like to build models that are so life-like that they cease to be models of life and become examples of life themselves" (quoted by [Jean-Philippe Rennard](https://arxiv.org/abs/cs/0502060)).

**The birds of Craig Reynolds.** On a screen birds fly. Each keeps to a few rules about those next to it, and what one sees is a flock. The birds are not real. But is the flock real? Yes, says Langton ([Kelly](#kelly-1994)). What is artificial is only the material. The thing itself really happens.

**From below.** No ant tells the others what to do. Each does something small, and out of this comes the order of the colony. This order then acts on the ants. In 1995 he said that one can be a mechanist and a vitalist at the same time ([in *The Third Culture*](#langton-1995)). There is nothing in the colony except the ants. And yet the pattern that they form acts on them.

---

## Between solid and fluid

When can something that merely follows the laws of physics begin to compute? It must be able to keep something, to pass it on and to change it. This is the question of a paper of [1990](#langton-1990).

Langton builds a dial. Among the states of a square one is *rest*. He counts how many entries in the rule do not lead to rest. This share he calls λ. At nought everything becomes still. Then he turns it up slowly. First every movement dies at once. Then some figures remain, which stand still or repeat. Then there comes a narrow stretch in which figures last very long, and some of them travel. And beyond this everything is in disorder.

One can compute best in the narrow stretch, he supposes. In the *Game of Life* there are small figures that stay where they are. They can serve as memory. Others travel, and can serve as messages. Where all is stiff nothing can be passed on, and where all is in turmoil nothing can be kept. He compares it with matter that is just between solid and fluid. Perhaps life began at such a place, and has had to take care ever since that it slips neither to the one side nor to the other.

He calls this a conjecture. He also says that the narrow stretch is not always at the same place, and that there may be better dials than his. For the place itself there is a name that has gone far beyond the subject, *the edge of chaos*. It is in the title of his paper, and [Norman Packard](#packard-1988) had already used it in 1988.

---

## Critics

**Is it at the edge that one computes?** Packard had set rules a task: find out whether more than half the squares were black at the beginning. He let the rules evolve, and reported that the good ones came to lie at the edge of chaos. [Melanie Mitchell, James Crutchfield and Peter Hraber](#mitchell-1993c) (1993) did it again. Theirs did not. The task treats black and white alike. So a good rule must do so too, and this alone puts it in the middle of the dial. Which rules are good depends on the task. If the conjecture means that every rule that computes something hard lies near the edge, it is false, they say. If it is meant only on the average, it has not been put exactly enough to be tested.

**A creature that does not eat.** The philosopher [Margaret Boden](#boden-1999) (1999) thinks that something is missing in the computer. A living body builds itself and keeps itself going, and for this it takes in energy and uses it sparingly. It needs matter. The creature on the screen gets its current from the wall. When it "eats", this is only shown. So there can be models of life in a computer, but no life.

**The pattern and its history.** [Francisco Varela](/positioning/persons/v/varela/) (1995) disagreed with him that the pattern is the thing itself. A living being is always in a certain place, and has a certain history, and one cannot take these away from it ([in the same book](#langton-1995)).

---

## References

- <span id="boden-1999"></span>**[Boden, Margaret A.](https://en.wikipedia.org/wiki/Margaret_Boden)** (1999). [Is metabolism necessary?](https://doi.org/10.1093/bjps/50.2.231) *British Journal for the Philosophy of Science* 50(2): 231–248.
- <span id="kelly-1994"></span>**[Kelly, Kevin](https://en.wikipedia.org/wiki/Kevin_Kelly_%28editor%29)** (1994). [*Out of Control*](https://kk.org/mt-files/outofcontrol/ch17-f.html), ch. 17. Reading, MA: Addison-Wesley.
- <span id="langton-1984"></span>**Langton, Christopher G.** (1984). [Self-reproduction in cellular automata](https://doi.org/10.1016/0167-2789%2884%2990256-2). *Physica D: Nonlinear Phenomena* 10(1–2): 135–144.
- <span id="langton-1986"></span>**Langton, Christopher G.** (1986). [Studying artificial life with cellular automata](https://doi.org/10.1016/0167-2789%2886%2990237-X). *Physica D: Nonlinear Phenomena* 22(1–3): 120–149.
- <span id="langton-1989"></span>**Langton, Christopher G.** (ed.) (1989). *Artificial Life: The Proceedings of an Interdisciplinary Workshop on the Synthesis and Simulation of Living Systems* (Santa Fe Institute Studies in the Sciences of Complexity 6). Redwood City, CA: Addison-Wesley.
- <span id="langton-1990"></span>**Langton, Christopher G.** (1990). [Computation at the edge of chaos: phase transitions and emergent computation](https://doi.org/10.1016/0167-2789%2890%2990064-V). *Physica D: Nonlinear Phenomena* 42(1–3): 12–37.
- <span id="langton-1995"></span>**Langton, Christopher G.** (1995). [A dynamical pattern](https://edge.org/node/21010). In John Brockman, *The Third Culture: Beyond the Scientific Revolution*. New York: Simon & Schuster.
- <span id="mitchell-1993c"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)**, [James P. Crutchfield](https://en.wikipedia.org/wiki/James_P._Crutchfield) and Peter T. Hraber (1993). [Dynamics, computation, and the "edge of chaos": a re-examination](https://arxiv.org/abs/adap-org/9306003). arXiv: adap-org/9306003.
- <span id="packard-1988"></span>**[Packard, Norman H.](https://en.wikipedia.org/wiki/Norman_Packard)** (1988). Adaptation toward the edge of chaos. In J. A. S. Kelso, A. J. Mandell and M. F. Shlesinger (eds), *Dynamic Patterns in Complex Systems*, 293–301. Singapore: World Scientific.
- <span id="sayama-2024"></span>**Sayama, Hiroki** and Chrystopher L. Nehaniv (2024). [Self-reproduction and evolution in cellular automata: 25 years after evoloops](https://arxiv.org/abs/2402.03961). *Artificial Life* 31(1): 81–95.

---

See also: [Complex adaptive systems](/positioning/subjects/c/complex-adaptive-systems/) · [Life: definitions](/positioning/subjects/l/life/definitions/)
