---
layout: default
lastmod: 2026-09-15
title: "David Wolpert"
description: "David Wolpert, physicist and computer scientist: the No Free Lunch theorems, the stochastic thermodynamics of computation, physical limits on inference."
summary: 'A physicist and computer scientist known for the No Free Lunch theorems of machine learning and optimisation, and for stacked generalization. His later work is on the stochastic thermodynamics of computation and the physical limits of inference.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Wolpert

# David Wolpert

David Wolpert, the computer scientist of the No Free Lunch theorems, is a physicist by training, with a career that has moved between physics, computer science and their interface. He worked at NASA Ames Research Center, where he led work on collective intelligence and multi-agent systems, and later became a professor at the Santa Fe Institute, where much of his thermodynamics-of-computation work has been done; he is also affiliated with the Complexity Science Hub in Vienna. His publication record spans machine learning, game theory, statistical physics and the foundations of computation.

---

## The No Free Lunch theorems

**The result.** Wolpert's "[The Lack of A Priori Distinctions Between Learning Algorithms](#wolpert-1996)" (1996) and, with [William Macready](#wolpert-1997), "No Free Lunch Theorems for Optimization" (1997) establish that averaged uniformly over all possible objective functions, every search or learning algorithm performs identically. Any algorithm that does better than random on some class of problems does correspondingly worse on another. The No Free Lunch theorems are among the most cited results in machine learning.

**What it means, and what it does not.** The theorems are often read as saying that machine learning is impossible or that algorithm choice does not matter, which inverts the point. What they establish is that performance is not a property of an algorithm alone: it is a relation between an algorithm and the structure of the problems it meets. An algorithm works because its assumptions match the world it is applied to — the assumptions are doing the work, and the theorems make them impossible to leave implicit. The uniform average over all possible problems is not a claim that real problems are uniformly distributed; it is the assumption under which the result is proved, and the practical moral is that the distribution matters and must be argued for.

**Stacked generalization.** A separate and heavily used contribution, introduced [in 1992](#wolpert-1992): combining the predictions of several models by training a further model on their outputs. Stacking became standard practice in applied machine learning, and both winning entries in the Netflix Prize used it.

---

## The thermodynamics of computation

The thermodynamics of computation is Wolpert's current programme, and a distinct field from information thermodynamics narrowly construed. Where the older literature, from [Rolf Landauer](#landauer-1961) (1961) on, concerned the cost of erasing a single bit, Wolpert's "[The stochastic thermodynamics of computation](#wolpert-2019)" (2019), the programmatic statement, treats the entropic costs of computational *structures* — circuits, logically reversible circuits, information ratchets, Turing machines — asking what a given computation must dissipate given how it is implemented.

He makes a historical argument about why the field changed. The thermodynamics of computation before about 2000 was built on equilibrium statistical mechanics, because that was the machinery available, while the processes it described are far from equilibrium. Stochastic thermodynamics — fluctuation theorems, trajectory-level definitions of heat and work — supplied the tools the subject had needed from the start, and the questions could then be posed properly.

Related work includes bounds on the thermodynamic cost of information flows and, with [Kolchinsky](#kolchinsky-2017), on how dissipation depends on the initial distribution over a system's states.

---

## Physical limits of inference

A third strand asks what an inference device embedded in the universe can establish about that universe. Wolpert's results here concern the impossibility of certain kinds of self-prediction and mutual prediction between physical inference devices — a physics-flavoured relative of the diagonal arguments in logic and computability, run on systems that are part of what they are trying to predict rather than standing outside it.

---

## Semantic information

With [Kolchinsky](#kolchinsky-2018) he co-authored the 2018 definition of semantic information in terms of viability and counterfactual intervention — the framework described on Kolchinsky's page. It is a minor part of Wolpert's corpus by volume and citation, and is not the reason for his standing, though the two share the underlying interest in what information costs and what it is for.

---

## References

- <span id="kolchinsky-2017"></span>**[Kolchinsky, Artemy](/positioning/persons/k/kolchinsky/)** and David H. Wolpert (2017). [Dependence of dissipation on the initial distribution over states](https://doi.org/10.1088/1742-5468/aa7ee1). *Journal of Statistical Mechanics: Theory and Experiment* 2017: 083202.
- <span id="kolchinsky-2018"></span>**[Kolchinsky, Artemy](/positioning/persons/k/kolchinsky/)** and David H. Wolpert (2018). [Semantic information, autonomous agency and non-equilibrium statistical physics](https://doi.org/10.1098/rsfs.2018.0041). *Interface Focus* 8(6): 20180041.
- <span id="landauer-1961"></span>**[Landauer, Rolf](/positioning/persons/l/landauer/)** (1961). [Irreversibility and heat generation in the computing process](https://doi.org/10.1147/rd.53.0183). *IBM Journal of Research and Development* 5(3): 183–191.
- <span id="wolpert-1992"></span>**Wolpert, David H.** (1992). [Stacked generalization](https://doi.org/10.1016/S0893-6080%2805%2980023-1). *Neural Networks* 5(2): 241–259.
- <span id="wolpert-1996"></span>**Wolpert, David H.** (1996). [The lack of a priori distinctions between learning algorithms](https://doi.org/10.1162/neco.1996.8.7.1341). *Neural Computation* 8(7): 1341–1390.
- <span id="wolpert-1997"></span>**Wolpert, David H.** and William G. Macready (1997). [No free lunch theorems for optimization](https://doi.org/10.1109/4235.585893). *IEEE Transactions on Evolutionary Computation* 1(1): 67–82.
- <span id="wolpert-2019"></span>**Wolpert, David H.** (2019). [The stochastic thermodynamics of computation](https://doi.org/10.1088/1751-8121/ab0850). *Journal of Physics A: Mathematical and Theoretical* 52(19): 193001.

---

See also: [Thermodynamics](/positioning/subjects/t/thermodynamics/)
