---
layout: default
lastmod: 2026-12-24
title: "Melanie Mitchell"
description: "Melanie Mitchell, computer scientist: Copycat and analogy-making, genetic algorithms, evolved cellular automata, complexity, and abstraction in AI."
summary: 'Melanie Mitchell is the American computer scientist who studies how machines and people see that two things are alike. To make an *analogy*, she holds, is to perceive two different things as the same at some abstract level. With Douglas Hofstadter she built *Copycat*, a program that does this with letters. She tested *genetic algorithms*, which breed solutions by selection, and found them slower than expected where they should have been best. With others she evolved rules by which cells solve a task together, and explained the study of *complexity* to general readers. Today''s AI, she argues, lacks humanlike abstraction.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Mitchell

# Melanie Mitchell

{% include person-summary.html %}

[Mitchell](https://www.santafe.edu/people/profile/melanie-mitchell) first studied mathematics. *Gödel, Escher, Bach*, a book by Douglas Hofstadter, led her to Michigan to work with him, and she took her doctorate there in 1990, with Hofstadter and [John Holland](/positioning/persons/h/holland/) as advisers ([2008](#mitchell-2008)). She worked at the Santa Fe Institute and at Los Alamos, and from 2004 taught at Portland State University. Since 2020 she has been professor at the Santa Fe Institute.

---

## Analogy

**Analogy-making** is for Mitchell the perceiving of two different things as the same at some abstract level ([2001](#mitchell-2001)). It happens when somebody hears about a friend's bad journey and says "the same thing happened to me", though it was another journey on another day.

**Conceptual slippage** is what makes this possible: one concept gives way to a near one. If *abc* becomes *abd*, what does *iijjkk* become? Most people say *iijjll*. The idea of a *letter* has slipped into that of a *group* of letters.

**Copycat** is the program with which Mitchell and Hofstadter modelled this ([*Analogy-Making as Perception*](#mitchell-1993), 1993). It solves such letter puzzles without any central control. Many small agents each look for something small, such as two equal letters. At first they try things at random, and the more order they find, the less they leave to chance. She compares it to a colony of ants ([2001](#mitchell-2001)).

---

## Evolution in the computer

**Genetic algorithms** look for a solution as evolution might: many attempts are made, the better ones are selected, and they are combined and changed at random. Holland had devised them, and Mitchell wrote an [introduction](#mitchell-1996) (1996).

**The Royal Road** is a test problem that Mitchell made up with Stephanie Forrest and Holland ([1992](#mitchell-1992)). It consists of nothing but *building blocks*, the short good pieces by whose combination Holland explained the success of genetic algorithms, so that a genetic algorithm should be at its best there. But in later experiments a much simpler program, which changed one symbol at a time (*hill climbing*), solved it about ten times faster. When a good piece spreads, useless symbols beside it are carried along (*hitchhiking*). Building blocks alone do not say when a genetic algorithm is the better method, they concluded ([Mitchell and Forrest](#mitchell-1998), 1998).

**Evolved cellular automata.** A *cellular automaton* is a row or sheet of cells, each of which changes by a rule that looks only at its neighbours. With James Crutchfield and others Mitchell let rules evolve by which 149 cells find out together whether black or white was more frequent at the beginning ([1996b](#mitchell-1996b)). Most rules only spread blocks of one colour. In a few, moving edges between patterns carried information along the row, and combined it where they met. The authors call this *emergent computation*: the whole computes, though no cell sees more than its neighbours.

**The edge of chaos** is the region between order and disorder, where [Christopher Langton](/positioning/persons/l/langton/) had supposed that computing arises. Norman Packard reported that evolved rules gather there. Mitchell, Peter Hraber and Crutchfield repeated Packard's experiment, and their rules did not gather there ([1993b](#mitchell-1993c)). Where good rules lie, they found, depends on the task. The conjecture, they wrote, had not been stated exactly enough to be tested, and a more exact one is not ruled out.

---

## Complexity

**Complexity** is the study of systems in which very many parts interact, and which cannot be understood from their parts alone. A hundred army ants on a flat place walk in a circle until they die, and half a million of them act like one intelligent being ([2014](#mitchell-2014)). The field looks for principles that such systems have in common. For general readers she wrote [*Complexity: A Guided Tour*](#mitchell-2009) (2009).

**No single definition.** There is for Mitchell no one good definition of *complexity*, nor of *emergence*, though she holds that emergence is real in some sense ([2008](#mitchell-2008)). The study of *chaos*, she adds, is a part of the field, and has shown that behaviour nobody can predict may come from simple and fully determined rules ([2014](#mitchell-2014)).

**The hope of a science.** Complexity is not yet a single science but the hope of one, she writes, in a phrase taken from [William James](/positioning/persons/j/james/) ([2014](#mitchell-2014)). She sees a danger that it will go the way of *cybernetics* and *general systems theory*, which had similar goals ([2008](#mitchell-2008)).

---

## Artificial intelligence

**Abstraction** is for Mitchell the ability to stretch a concept to new cases. People bridge a gap, and speak of the bridge of a song. No AI system, she wrote in 2021, is anywhere close to this ([2021a](#mitchell-2021)). [*Artificial Intelligence: A Guide for Thinking Humans*](#mitchell-2019) (2019) explains to general readers what such systems can do and what they cannot.

**Four fallacies** explain for her why thinking machines have so often been announced too soon ([2021b](#mitchell-2021b)). The first is to take a small step for the start of the road to the goal. The second is to think that what is easy for people is easy for machines. The third is to say that a program *learns* or *understands*, and to be misled by one's own words. The fourth is to place intelligence in the brain alone, without the body.

**Understanding in language models.** Whether language models understand is disputed. With [David Krakauer](#mitchell-2023) (2023) Mitchell sets out both sides, and suggests that there may be more than one kind of understanding. With [Martha Lewis](#lewis-2024) (2024) she tested language models on letter puzzles with the alphabet in a different order. On the simpler ones people did almost as well as before, and the models much worse. The number of right answers alone can mislead, she and others found with picture puzzles, since a right answer may rest on the wrong rule ([Beger and others](#beger-2026), 2026).

---

## Criticism

**Analogy as perception.** The view that Mitchell shares with Hofstadter and his group, that to make an analogy is to perceive, is too vague to work with, object [Kenneth Forbus, Dedre Gentner and others](#forbus-1998) (1998). For them one finds an analogy by comparing how two things are built, and in the same way in every field, while *Copycat* knows only letters. What *Copycat* knew had been put in by hand and not learned, Mitchell herself [later](#mitchell-2021) wrote.

**Models that fail at counting.** Language models solve such puzzles as well as people, [Taylor Webb, Keith Holyoak and Hongjing Lu](#webb-2023) (2023) had found. That they fail when the alphabet is changed shows for them only that the models count badly ([2024](#webb-2024)). Lewis and Mitchell answer that one need not count. One need only understand what *next* means.

---

## References

- <span id="beger-2026"></span>**Beger, Claas**, and others, with Melanie Mitchell (2026). [Distinguishing performance from competence in evaluations of humanlike abstract reasoning](https://arxiv.org/abs/2510.02125). *NeurIPS 2026*, Track on Evaluations and Datasets.
- <span id="forbus-1998"></span>**Forbus, Kenneth D.**, [Dedre Gentner](https://en.wikipedia.org/wiki/Dedre_Gentner), Arthur B. Markman and Ronald W. Ferguson (1998). [Analogy just looks like high level perception](https://www.qrg.northwestern.edu/papers/Files/Analogy_Just_Looks_Like_1998_Gentner.pdf). *Journal of Experimental & Theoretical Artificial Intelligence* 10(2): 231–257.
- <span id="lewis-2024"></span>**Lewis, Martha** and Melanie Mitchell (2024). [Evaluating the robustness of analogical reasoning in large language models](https://arxiv.org/abs/2411.14215). arXiv:2411.14215.
- <span id="mitchell-1992"></span>**Mitchell, Melanie**, [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) and John H. Holland (1992). The royal road for genetic algorithms: fitness landscapes and GA performance. In Francisco J. Varela and Paul Bourgine (eds), *Toward a Practice of Autonomous Systems: Proceedings of the First European Conference on Artificial Life*, 245–254. Cambridge, MA: MIT Press.
- <span id="mitchell-1993"></span>**Mitchell, Melanie** (1993a). *Analogy-Making as Perception: A Computer Model*. Cambridge, MA: MIT Press.
- <span id="mitchell-1993c"></span>**Mitchell, Melanie**, [James P. Crutchfield](https://en.wikipedia.org/wiki/James_P._Crutchfield) and Peter T. Hraber (1993b). [Dynamics, computation, and the "edge of chaos": a re-examination](https://arxiv.org/abs/adap-org/9306003). arXiv: adap-org/9306003.
- <span id="mitchell-1996"></span>**Mitchell, Melanie** (1996a). [*An Introduction to Genetic Algorithms*](https://doi.org/10.7551/mitpress/3927.001.0001). Cambridge, MA: MIT Press.
- <span id="mitchell-1996b"></span>**Mitchell, Melanie**, [James P. Crutchfield](https://en.wikipedia.org/wiki/James_P._Crutchfield) and Rajarshi Das (1996b). [Evolving cellular automata with genetic algorithms: a review of recent work](https://melaniemitchell.me/PapersContent/evca-review.pdf).
- <span id="mitchell-1998"></span>**Mitchell, Melanie** and [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) (1998). [Fitness landscapes: Royal Road functions](https://melaniemitchell.me/PapersContent/handbook-of-ec-rr.pdf). In *Handbook of Evolutionary Computation*.
- <span id="mitchell-2001"></span>**Mitchell, Melanie** (2001). [Analogy-making as a complex adaptive system](https://melaniemitchell.me/PapersContent/amcas.pdf). In Lee Segel and Irun Cohen (eds), *Design Principles for the Immune System and Other Distributed Autonomous Systems*. New York: Oxford University Press.
- <span id="mitchell-2008"></span>**Mitchell, Melanie** (2008). [Five questions](https://melaniemitchell.me/EssaysContent/Mitchell5Q.pdf). In Carlos Gershenson (ed.), *Complexity: 5 Questions*. Automatic Press.
- <span id="mitchell-2009"></span>**Mitchell, Melanie** (2009). *Complexity: A Guided Tour*. New York: Oxford University Press.
- <span id="mitchell-2014"></span>**Mitchell, Melanie** (2014). [How can the study of complexity transform our understanding of the world?](https://melaniemitchell.me/EssaysContent/MitchellBigQuestionsEssay.pdf) *Big Questions Online*.
- <span id="mitchell-2019"></span>**Mitchell, Melanie** (2019). *Artificial Intelligence: A Guide for Thinking Humans*. New York: Farrar, Straus and Giroux.
- <span id="mitchell-2021"></span>**Mitchell, Melanie** (2021a). [Abstraction and analogy-making in artificial intelligence](https://arxiv.org/abs/2102.10717). *Annals of the New York Academy of Sciences* 1505(1): 79–101.
- <span id="mitchell-2021b"></span>**Mitchell, Melanie** (2021b). [Why AI is harder than we think](https://arxiv.org/abs/2104.12871). arXiv:2104.12871.
- <span id="mitchell-2023"></span>**Mitchell, Melanie** and [David C. Krakauer](https://en.wikipedia.org/wiki/David_Krakauer) (2023). [The debate over understanding in AI's large language models](https://arxiv.org/abs/2210.13966). *Proceedings of the National Academy of Sciences* 120(13).
- <span id="webb-2023"></span>**Webb, Taylor**, [Keith J. Holyoak](https://en.wikipedia.org/wiki/Keith_Holyoak) and Hongjing Lu (2023). [Emergent analogical reasoning in large language models](https://arxiv.org/abs/2212.09196). *Nature Human Behaviour* 7(9): 1526–1541.
- <span id="webb-2024"></span>**Webb, Taylor**, [Keith J. Holyoak](https://en.wikipedia.org/wiki/Keith_Holyoak) and Hongjing Lu (2024). [Evidence from counterfactual tasks supports emergent analogical reasoning in large language models](https://arxiv.org/abs/2404.13070). arXiv:2404.13070.
