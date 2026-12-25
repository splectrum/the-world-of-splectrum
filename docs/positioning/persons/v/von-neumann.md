---
layout: default
lastmod: 2026-12-24
title: "John von Neumann (1903–1957)"
description: "John von Neumann, mathematician: quantum mechanics in Hilbert space, game theory and the minimax theorem, the stored program, self-reproducing automata."
summary: 'John von Neumann was the Hungarian-American mathematician who gave several sciences their exact form. He put quantum mechanics on a rigorous basis, in Hilbert space, and set side by side the two kinds of change from which the measurement problem arises. With Oskar Morgenstern he gave game theory, the mathematics of choices that depend on what others choose, its first general form. His report of 1945 described the computer that keeps program and data in one memory. And he showed how a machine can reproduce, by using its own description twice: once to be read and once to be copied.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Von Neumann

# John von Neumann (1903–1957)

{% include person-summary.html %}

[Von Neumann](https://mathshistory.st-andrews.ac.uk/Biographies/Von_Neumann/) was born in Budapest in 1903. In 1926 he took a diploma in chemistry in Zürich and a doctorate in mathematics in Budapest. He worked on the foundations of set theory, and in Göttingen with [David Hilbert](/positioning/persons/h/hilbert/); what [Kurt Gödel](/positioning/persons/g/godel/)'s theorems meant for Hilbert's program he saw at once, as Gödel's page tells. He taught in Berlin and Hamburg, and was at Princeton from 1930, from 1933 as one of the first professors at the Institute for Advanced Study. During and after the war he advised the American government. He died in Washington in 1957.

---

## Quantum mechanics

**Hilbert space.** Around 1926 there were two forms of quantum theory, the matrices of [Werner Heisenberg](/positioning/persons/h/heisenberg/) and the waves of [Erwin Schrödinger](/positioning/persons/s/schrodinger/). Von Neumann gave both one rigorous form, in papers of 1927 and in [a book](#von-neumann-1932) of 1932: the states and the measurable quantities of a system are described in a *Hilbert space*, a space of vectors that often has infinitely many dimensions. This became the definitive form where mathematical rigour is asked for. He also gave a strict proof that the two older forms are equivalent, which Schrödinger had only sketched ([Kronz and Lupher](#kronz-2024)).

**The measurement problem.** The book sets two kinds of change side by side. Left alone, the state of a system changes continuously, in a way that can be reversed. On measurement it jumps, irreversibly, and only the probability of each result can be known; this is the *collapse* of the state. How the two fit together is now called the measurement problem. The line between what is observed and the observer must be drawn somewhere, and he showed that the predictions are the same wherever it is drawn. That consciousness causes the jump is often ascribed to him, but wrongly ([Myrvold](#myrvold-2022)); it was [Eugene Wigner](/positioning/persons/w/wigner/) who took up that thought.

**Von Neumann entropy.** To describe a system whose exact state is not known he introduced the *density matrix*, one mathematical object for a mixture of states, and with it a measure of how mixed the state is, now called the *von Neumann entropy* ([1927](#von-neumann-1927)). It is zero when the state is known exactly, and measurement as a rule raises it ([Petz](#petz-2001)). Its place among the other meanings of *entropy*, and the story of his advice to [Claude Shannon](/positioning/persons/s/shannon/) on using the word, are told under [entropy](/positioning/subjects/e/entropy/).

**The proof against hidden variables.** The book of 1932 also set out to prove that nothing hidden behind quantum mechanics could fix the outcomes of measurement. The proof assumes that the average of a sum of two quantities is always the sum of their averages, as it is in quantum mechanics. [Grete Hermann](#hermann-1935) (1935) and [John Bell](/positioning/persons/b/bell/) ([1966](#bell-1966)) objected that a theory of hidden quantities need not grant this. This is now the common view; [Jeffrey Bub](#bub-2010) (2010) holds that von Neumann meant to exclude only theories that keep the quantum way of representing quantities.

**Operator algebras.** With F. J. Murray he studied systems of operators on a Hilbert space as mathematical objects of their own ([1936](#murray-1936)). They are now called *von Neumann algebras* and are used in quantum field theory ([Kronz and Lupher](#kronz-2024)).

---

## Game theory

**The theory of games.** In a game the best choice depends on what the others choose, and they are reasoning in the same way. Von Neumann proved its central theorem, the minimax theorem, in a [paper of 1928](#von-neumann-1928), and with the economist Oskar Morgenstern gave the subject its first general mathematical form in [*Theory of Games and Economic Behavior*](#von-neumann-1944) (1944). It became a tool of economics, politics and biology ([Ross](#ross-2023)).

**The minimax theorem.** In a *zero-sum* game one side gains only what the other loses. For every such game between two players, the theorem of 1928 states, each has a best strategy, provided they may leave the choice between moves to chance in the right proportions, which is called a *mixed strategy*. The best strategy secures its player a certain average result whatever the other does, and the other can hold them to exactly that. [Ernst Zermelo](/positioning/persons/z/zermelo/) had shown something related for chess. An example in the book of 1944 is the flight of Sherlock Holmes from Moriarty, where each must guess at which station the other will leave the train: Holmes should let chance decide, and get out at the earlier station with a probability of six in ten.

---

## The computer

**The stored program.** The [report on the EDVAC](#von-neumann-1945) (1945) describes a computer with a part that calculates, a part that controls, a memory, and input and output. Instructions are kept in the same memory as the data, so that a new problem needs new instructions and not a rebuilt machine. The report set out the ideas of the group that built the ENIAC. The design is called the *von Neumann architecture* because he made it widely known. The idea goes back to [Alan Turing](/positioning/persons/t/turing/) (1936), and J. Presper Eckert seems to have reached it on his own ([Copeland](#copeland-2006)). Since only one word at a time passes between memory and calculator, [John Backus](#backus-1978) (1978) spoke of the *von Neumann bottleneck*.

---

## Machines that reproduce

**The self-reproducing automaton.** Machines usually make things simpler than themselves, while living things produce others as complex, and in evolution more complex ones. Von Neumann asked what this takes ([lectures of 1948–49](#von-neumann-1966), printed 1966). His answer starts from a *universal constructor*, a machine that builds whatever is described to it. Give it a description of itself, together with a part that copies descriptions, and it can produce a machine with the same description. The description is thus used in two ways: it is read as an instruction, and it is copied without being read. An error in the copying can be passed on, so that such machines can in principle evolve.

**Cellular automata.** A cellular automaton is a grid of cells, each of which changes by a rule that looks at its neighbours. On a suggestion of Stanisław Ulam von Neumann began to work out his self-reproducing machine in this form ([Berto and Tagliabue](#berto-2023)); Arthur Burks, his editor, showed how to complete the design ([1966](#von-neumann-1966)). Cellular automata became a field of study, taken up by [Stephen Wolfram](/positioning/persons/w/wolfram/), and [Christopher Langton](/positioning/persons/l/langton/) ([1984](#langton-1984)) found that a much simpler pattern can copy itself if it need not be able to build everything. The line leads to artificial life and [complex adaptive systems](/positioning/subjects/c/complex-adaptive-systems/ideas-and-roots/#where-the-study-came-from).

---

## References

- <span id="backus-1978"></span>**[Backus, John](https://en.wikipedia.org/wiki/John_Backus)** (1978). [Can programming be liberated from the von Neumann style? A functional style and its algebra of programs](https://doi.org/10.1145/359576.359579). *Communications of the ACM* 21(8): 613–641.
- <span id="bell-1966"></span>**[Bell, John S.](/positioning/persons/b/bell/)** (1966). [On the problem of hidden variables in quantum mechanics](https://doi.org/10.1103/RevModPhys.38.447). *Reviews of Modern Physics* 38(3): 447–452.
- <span id="berto-2023"></span>**Berto, Francesco** and Jacopo Tagliabue (2023). [Cellular automata](https://plato.stanford.edu/entries/cellular-automata/). *Stanford Encyclopedia of Philosophy* (first published 2012).
- <span id="bub-2010"></span>**[Bub, Jeffrey](https://en.wikipedia.org/wiki/Jeffrey_Bub)** (2010). [Von Neumann's "no hidden variables" proof: a re-appraisal](https://doi.org/10.1007/s10701-010-9480-9). *Foundations of Physics* 40: 1333–1340.
- <span id="copeland-2006"></span>**Copeland, B. Jack** (2006). [The modern history of computing](https://plato.stanford.edu/entries/computing-history/). *Stanford Encyclopedia of Philosophy* (first published 2000).
- <span id="hermann-1935"></span>**[Hermann, Grete](https://en.wikipedia.org/wiki/Grete_Hermann)** (1935). Die naturphilosophischen Grundlagen der Quantenmechanik. *Abhandlungen der Fries'schen Schule* 6: 75–152. English: [Natural-philosophical foundations of quantum mechanics](https://doi.org/10.1007/978-94-024-0970-3_15), 2016.
- <span id="kronz-2024"></span>**Kronz, Fred** and Tracy Lupher (2024). [Quantum theory and mathematical rigor](https://plato.stanford.edu/entries/qt-nvd/). *Stanford Encyclopedia of Philosophy* (first published 2004).
- <span id="langton-1984"></span>**[Langton, Christopher G.](/positioning/persons/l/langton/)** (1984). [Self-reproduction in cellular automata](https://doi.org/10.1016/0167-2789%2884%2990256-2). *Physica D: Nonlinear Phenomena* 10(1–2): 135–144.
- <span id="murray-1936"></span>**Murray, F. J.** and John von Neumann (1936). [On rings of operators](https://doi.org/10.2307/1968693). *Annals of Mathematics* 37(1): 116–229.
- <span id="myrvold-2022"></span>**Myrvold, Wayne C.** (2022). [Philosophical issues in quantum theory](https://plato.stanford.edu/entries/qt-issues/). *Stanford Encyclopedia of Philosophy* (first published 25 July 2016; substantive revision 23 March 2022).
- <span id="petz-2001"></span>**Petz, Dénes** (2001). [Entropy, von Neumann and the von Neumann entropy](https://arxiv.org/abs/math-ph/0102013). arXiv.
- <span id="ross-2023"></span>**Ross, Don** (2023). [Game theory](https://plato.stanford.edu/entries/game-theory/). *Stanford Encyclopedia of Philosophy* (first published 1997).
- <span id="von-neumann-1927"></span>**von Neumann, John** (1927). Thermodynamik quantenmechanischer Gesamtheiten. *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen* 1927: 273–291.
- <span id="von-neumann-1928"></span>**von Neumann, John** (1928). [Zur Theorie der Gesellschaftsspiele](https://doi.org/10.1007/BF01448847). *Mathematische Annalen* 100: 295–320.
- <span id="von-neumann-1932"></span>**von Neumann, John** (1932). *Mathematische Grundlagen der Quantenmechanik*. Berlin: Springer (linked: the [1996 reprint](https://doi.org/10.1007/978-3-642-61409-5)).
- <span id="von-neumann-1944"></span>**von Neumann, John** and [Oskar Morgenstern](https://en.wikipedia.org/wiki/Oskar_Morgenstern) (1944). *Theory of Games and Economic Behavior*. Princeton: Princeton University Press (linked: the [60th-anniversary edition](https://doi.org/10.1515/9781400829460), 2007).
- <span id="von-neumann-1945"></span>**von Neumann, John** (1945). First draft of a report on the EDVAC (linked: the [1993 edition](https://doi.org/10.1109/85.238389) in *IEEE Annals of the History of Computing* 15(4): 27–75).
- <span id="von-neumann-1966"></span>**von Neumann, John** (1966). [*Theory of Self-Reproducing Automata*](https://archive.org/details/theoryofselfrepr00vonn_0), ed. [Arthur W. Burks](https://en.wikipedia.org/wiki/Arthur_Burks). Urbana: University of Illinois Press.
