---
layout: default
lastmod: 2026-12-23
title: "Melanie Mitchell"
description: "Melanie Mitchell, computer scientist: letter puzzles and what is the same, cells that vote, water under the bridge, and tests for machines."
summary: 'A computer scientist and complexity researcher at the Santa Fe Institute. Known for the Copycat model of analogy-making (with Douglas Hofstadter), work on genetic algorithms and evolved cellular automata, tests of analogy in language models, *Complexity: A Guided Tour* (2009), and *Artificial Intelligence: A Guide for Thinking Humans* (2019).'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Mitchell

# Melanie Mitchell

[Melanie Mitchell](https://www.santafe.edu/people/profile/melanie-mitchell), the computer scientist who asks what it takes to see that two things are alike, first studied mathematics. A book by [Douglas Hofstadter](https://en.wikipedia.org/wiki/Douglas_Hofstadter), *Gödel, Escher, Bach*, led her to Michigan to work with him, and she took her doctorate there in 1990. [John Holland](/positioning/persons/h/holland/) was her other teacher. She worked at the Santa Fe Institute and at Los Alamos, and from 2004 she taught at Portland State University. Since 2020 she has been professor at the Santa Fe Institute.

---

## The same thing happened to me

A friend tells you that the plane was late and the luggage was lost. "The same thing happened to me", you say. But it was another plane and another day. What then is the same?

Hofstadter had made this small enough to look at closely, with puzzles of letters. If *abc* becomes *abd*, what does *ijk* become? *ijl*, say most people. And *iijjkk*? Most say *iijjll*. So one no longer thinks of letters but of pairs. The idea of a *letter* has slipped into that of a *group*. And *xyz*? Most people begin again at the front and say *xya*. But in this little world nothing comes after *z*. One can say *xyd*. But one can also begin at the other end and go backwards, and then it is *wyz*. The last has become the first, and the next has become the one before.

**A program without a master.** For her doctorate she wrote *Copycat*, a program that solves such puzzles. In it there are many small helpers. Each looks for something small, for two equal letters or for a row. None sees the whole. As long as nothing fits, they try this and that. The more order there is, the more they keep to what they have. She compares it to ants. Most follow the strong trail, but some still wander ([2001](#mitchell-2001)).

*mrrjjj* gave *mrrkkk* seven hundred times out of a thousand. But 42 times it gave *mrrjjjj*. Then the program had noticed that there are one, two and three letters, and it made it one, two and four. This came seldom, and the program itself rated it higher.

---

## Cells that vote

A hundred and forty-nine cells stand in a row, black or white. Each sees only itself and three neighbours on each side. If there were more black ones at the beginning, all are to become black in the end, and otherwise white. How can they know? Nobody can count them all.

If every cell does what most of those around it do, there come to be blocks, and nothing moves any more. With James Crutchfield and others she let rules for this task evolve ([1996](#mitchell-1996b)). Most of what came out was simple. But a few rules did something nobody had put in. Edges between two patterns wandered along the row like messages. Where two of them met, they became something new, and in this way what was known here got to there.

A colony of ants is like this too. She takes an example from the biologist Nigel Franks, the army ants. A hundred of them on a flat place walk in a circle until they die. Half a million of them act together like a single intelligent being. The study of *complexity* looks for what such things have in common ([*Complexity: A Guided Tour*](#mitchell-2009), 2009). Is it a science? Not yet a single one. It is still the hope of a science, she writes in [2014](#mitchell-2014) with a word of [William James](/positioning/persons/j/james/), and she thinks that it is a good hope. (On a test of genetic algorithms that she made with Holland, see [Holland](/positioning/persons/h/holland/).)

---

## Water under the bridge

A program can say that there is a bridge in a picture. But people also speak of bridging a gap, and of the bridge of a song, and say that something is water under the bridge. Whoever knows what a bridge is understands all this. A concept is something that one can stretch. In [2021](#mitchell-2021) she wrote that no program was anywhere near this. In [*Artificial Intelligence: A Guide for Thinking Humans*](#mitchell-2019) (2019) she explains to general readers what such programs can do and what they cannot.

**Four mistakes.** Why has it so often been said that thinking machines would soon be here? She names four reasons ([2021](#mitchell-2021b)). One takes a small step to be the beginning of the way to the goal. One thinks that what is easy for us is easy for a machine. One says that a program *learns* or *understands*, and then believes one's own words. And one thinks that all intelligence sits in the brain, as if the body had nothing to do with it.

**And the programs that speak?** Do they understand what they say? With [David Krakauer](#mitchell-2023) (2023) she sets out both sides. Perhaps there is more than one kind of understanding, they write, and a new kind has come into the world. Then she tried it out. With [Martha Lewis](#lewis-2024) (2024) she gave the letter puzzles to people and to programs. This time the alphabet was in a different order. On the simple puzzles people managed almost as well as before, and the programs became much worse. On the hard ones both did badly. In another study models had to solve picture puzzles and also give the rule ([Claas Beger and others](#beger-2026), 2026). When the pictures were given as numbers, up to a quarter of the right answers came with a rule that was not the one meant. When the models were shown the pictures, they more often found the rule than the answer. So one should not only look at how many answers are right. This can deceive in both directions.

---

## Critics

**Is it seeing?** To find a likeness is a kind of perceiving: so Hofstadter and his group had put it. This is too vague to work with, object [Kenneth Forbus, Dedre Gentner and two others](#forbus-1998) (1998). In their view one has two things before one and compares how they are built. One does this in the same way in every field. *Copycat* knows only letters. It could do nothing else, and it could not be reminded of anything it had met before. Mitchell herself writes [later](#mitchell-2021) that what *Copycat* knew had been put in by hand and not learnt.

**They can do it after all.** [Taylor Webb, Keith Holyoak and Hongjing Lu](#webb-2023) (2023) gave such puzzles to a language model, and in most tasks it was as good as people or better. That it fails with the strange alphabets shows only that it counts badly, they [wrote](#webb-2024) later. If it is allowed to write a small program that counts, it is as good as people again. Lewis and Mitchell reply that one need not count. One need only understand what *next* means here. So it is still a question what these puzzles measure.

---

## References

- <span id="beger-2026"></span>**Beger, Claas**, and others, with Melanie Mitchell (2026). [Distinguishing performance from competence in evaluations of humanlike abstract reasoning](https://arxiv.org/abs/2510.02125). *NeurIPS 2026*, Track on Evaluations and Datasets.
- <span id="forbus-1998"></span>**Forbus, Kenneth D.**, [Dedre Gentner](https://en.wikipedia.org/wiki/Dedre_Gentner), Arthur B. Markman and Ronald W. Ferguson (1998). [Analogy just looks like high level perception](https://www.qrg.northwestern.edu/papers/Files/Analogy_Just_Looks_Like_1998_Gentner.pdf). *Journal of Experimental & Theoretical Artificial Intelligence* 10(2): 231–257.
- <span id="lewis-2024"></span>**Lewis, Martha** and Melanie Mitchell (2024). [Evaluating the robustness of analogical reasoning in large language models](https://arxiv.org/abs/2411.14215). arXiv:2411.14215.
- <span id="mitchell-1996b"></span>**Mitchell, Melanie**, [James P. Crutchfield](https://en.wikipedia.org/wiki/James_P._Crutchfield) and Rajarshi Das (1996). [Evolving cellular automata with genetic algorithms: a review of recent work](https://melaniemitchell.me/PapersContent/evca-review.pdf).
- <span id="mitchell-2001"></span>**Mitchell, Melanie** (2001). [Analogy-making as a complex adaptive system](https://melaniemitchell.me/PapersContent/amcas.pdf). In Lee Segel and Irun Cohen (eds), *Design Principles for the Immune System and Other Distributed Autonomous Systems*. New York: Oxford University Press.
- <span id="mitchell-2009"></span>**Mitchell, Melanie** (2009). *Complexity: A Guided Tour*. New York: Oxford University Press.
- <span id="mitchell-2014"></span>**Mitchell, Melanie** (2014). [How can the study of complexity transform our understanding of the world?](https://melaniemitchell.me/EssaysContent/MitchellBigQuestionsEssay.pdf) *Big Questions Online*.
- <span id="mitchell-2019"></span>**Mitchell, Melanie** (2019). *Artificial Intelligence: A Guide for Thinking Humans*. New York: Farrar, Straus and Giroux.
- <span id="mitchell-2021"></span>**Mitchell, Melanie** (2021). [Abstraction and analogy-making in artificial intelligence](https://arxiv.org/abs/2102.10717). *Annals of the New York Academy of Sciences* 1505(1): 79–101.
- <span id="mitchell-2021b"></span>**Mitchell, Melanie** (2021). [Why AI is harder than we think](https://arxiv.org/abs/2104.12871). arXiv:2104.12871.
- <span id="mitchell-2023"></span>**Mitchell, Melanie** and [David C. Krakauer](https://en.wikipedia.org/wiki/David_Krakauer) (2023). [The debate over understanding in AI's large language models](https://arxiv.org/abs/2210.13966). *Proceedings of the National Academy of Sciences* 120(13).
- <span id="webb-2023"></span>**Webb, Taylor**, [Keith J. Holyoak](https://en.wikipedia.org/wiki/Keith_Holyoak) and Hongjing Lu (2023). [Emergent analogical reasoning in large language models](https://arxiv.org/abs/2212.09196). *Nature Human Behaviour* 7(9): 1526–1541.
- <span id="webb-2024"></span>**Webb, Taylor**, [Keith J. Holyoak](https://en.wikipedia.org/wiki/Keith_Holyoak) and Hongjing Lu (2024). [Evidence from counterfactual tasks supports emergent analogical reasoning in large language models](https://arxiv.org/abs/2404.13070). arXiv:2404.13070.

---

See also: [Complex adaptive systems](/positioning/subjects/c/complex-adaptive-systems/)
