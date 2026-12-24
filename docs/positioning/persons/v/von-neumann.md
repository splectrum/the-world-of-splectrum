---
layout: default
lastmod: 2026-12-23
title: "John von Neumann (1903–1957)"
description: "John von Neumann, mathematician: where the observer begins, Holmes and Moriarty, orders in the memory, and a machine that makes itself."
summary: 'A mathematician who gave quantum mechanics its Hilbert-space formulation (1927, 1932), proved the minimax theorem (1928), wrote *Theory of Games and Economic Behavior* with Oskar Morgenstern (1944), described the stored-program computer architecture (1945) and developed the theory of self-reproducing automata. He also worked in set theory and operator algebras.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Von Neumann

# John von Neumann (1903–1957)

[John von Neumann](https://mathshistory.st-andrews.ac.uk/Biographies/Von_Neumann/), the mathematician who gave several sciences their exact form, was born in Budapest in 1903. In 1926 he took a diploma in chemistry in Zürich and a doctorate in mathematics in Budapest. He worked in Göttingen with David Hilbert and taught in Berlin and Hamburg. From 1930 he was at Princeton, and from 1933 one of the first professors at the Institute for Advanced Study there. During the war and after it he advised the American government. He died in Washington in 1957. He also worked on the foundations of the theory of sets and on algebra.

---

## Where does the observer begin?

About 1926 there were two versions of quantum theory. [Werner Heisenberg](/positioning/persons/h/heisenberg/) calculated with tables of numbers, and [Erwin Schrödinger](/positioning/persons/s/schrodinger/) with a wave. Von Neumann gave both a single exact form, and it is still used. He gathered it in [a book](#von-neumann-1932) of 1932. As long as one leaves things alone, they change smoothly, and one can calculate how. When one measures, there is a jump, and one can only say how probable each result is.

But when does one measure? I want to know how warm it is. I can say: the thermometer shows it. Or I follow the mercury, and say that somebody sees how long the column is. Or I follow the light into the eye, and from there into the brain. However far I go, at some point I must say: this is now seen by the observer. The world must be divided into what is observed and the one who observes. Where one draws the line is largely left to us. Von Neumann showed that the predictions are the same, wherever it is.

He is often read as having said that consciousness makes the jump. That is a mistake, according to [Wayne Myrvold](#myrvold-2022). It was [Eugene Wigner](/positioning/persons/w/wigner/) who went on to that question.

**How much one does not know.** In [1927](#von-neumann-1927) he had asked what entropy is for such states. He imagined a gas in a box, with walls that let through one kind and keep back another. If one knows the state exactly, the entropy is nought. The more mixed the state is, the larger it is. Later he counted this among the works that connect entropy with missing information ([1966](#von-neumann-1966)). ([Dénes Petz](#petz-2001) explains the argument.)

---

## Holmes and Moriarty

Sherlock Holmes flees by train from London to Dover. Moriarty is behind him with a special train. There is a single stop between, in Canterbury. If both get off at the same place, Holmes is lost. Where should he get off? If he thinks that Dover is better, Moriarty will think of this too. So Canterbury? But Moriarty can think of that as well. There is no end to it.

This example stands in the book on games that he wrote with the economist Oskar Morgenstern ([1944](#von-neumann-1944)). The way out is surprising. Holmes should leave it to chance, but with the right chances: six times out of ten Canterbury ([Yasuhiro Sakai](#sakai-2021) discusses the case). The number depends on how much each outcome is worth to them. Then Moriarty can think as hard as he likes, and it helps him no further.

It holds in general, as von Neumann had proved in [1928](#von-neumann-1928). If two people play and what the one wins the other loses, there is for each a best way of playing, if he may leave it to chance. With it he can be sure of a certain result on average, whatever the other does. And the other can hold him to exactly this. In his simplified poker one should bluff with the worst cards, and not with the middling ones. Others had thought about games before him, among them [Ernst Zermelo](/positioning/persons/z/zermelo/) about chess.

---

## Orders in the memory

A machine that is to solve every kind of problem must be told each time what to do. In a [report](#von-neumann-1945) of 1945 von Neumann describes how. Such a machine needs a part that calculates, a part that controls, a memory, and a way in and a way out. In the memory are the numbers with which it works. The orders are there too. At the beginning of each word there is a sign that says whether it is a number or an order. For a new problem one need not rebuild anything. One writes something else into the memory.

The report came out of the work of a group. It says also that the machine should do one thing after another, because it is simpler. And it compares the parts with nerve cells, which either give a signal or do not.

---

## A machine that makes itself

A machine tool is more complicated than what it makes. With living things it is otherwise. They have young that are like them, and in the course of time there have even come more complicated ones. How is this possible? Von Neumann thinks that there is a boundary ([1966](#von-neumann-1966), from his lectures). Below it everything that is made is simpler than what makes it. Above it this need not be so.

He imagines a machine that swims among spare parts. It has three helpers. The first builds whatever is written on a strip. The second copies every strip and does not mind what is on it. The third sees to it that they work one after the other. Now give it the strip on which it is itself described. The second copies the strip, the first builds the machine, and the third puts the copy into it. There are now two of them, and each has its description.

So the strip is used in two ways. Once it is read, and once it is only copied. No part can make itself. All of them together can. And if there is a mistake in the strip, it is passed on. Mostly this is the end. But if it is in something additional, which is not needed for the copying, then the descendants have it too.

Later he moved this on to a sheet of squares, on a suggestion of Stanisław Ulam. Each square is in one of 29 states and looks at its four neighbours. He did not finish the design. Arthur Burks, who edited it after his death, showed how to do it. Von Neumann saw himself what is left out here. The parts are there from the start. How such parts can come about at all is perhaps the more important half of the question.

---

## Critics

**What the proof assumes.** In 1932 he also wanted to prove that there can be nothing hidden behind quantum theory that settles everything. In doing so he takes for granted that averages can be added, even for things that one cannot measure at the same time. It is true of the averages of quantum theory. But why should it hold for what is hidden? So asked [Grete Hermann](#hermann-1935) (1935), and later [John Bell](/positioning/persons/b/bell/) ([1966](#bell-1966)). [Jeffrey Bub](#bub-2010) (2010) defends him: he had only excluded theories that keep the mathematics of quantum theory. [N. David Mermin and Rüdiger Schack](#mermin-2018) (2018) have weighed this and find that Hermann and Bell are right.

**The narrow tube.** Between the memory and the part that calculates there is a kind of tube, and only one word can go through it at a time. The computer scientist [John Backus](#backus-1978) (1978) called it the *von Neumann bottleneck*. What disturbed him was not only that it is slow. We have become used to thinking one word at a time.

**Must it be able to do everything?** Von Neumann's machine can build anything that is described to it, and this had become the test. But then no living thing would count, objected [Christopher Langton](/positioning/persons/l/langton/) ([1984](#langton-1984)), for none has been shown to do that. He designed a small loop that makes only itself. It too uses its description twice. But its descendants are all alike. What von Neumann also wanted, that something new can be inherited, is lacking in it ([Hiroki Sayama and Chrystopher Nehaniv](#sayama-2024)).

---

## References

- <span id="backus-1978"></span>**[Backus, John](https://en.wikipedia.org/wiki/John_Backus)** (1978). [Can programming be liberated from the von Neumann style? A functional style and its algebra of programs](https://doi.org/10.1145/359576.359579). *Communications of the ACM* 21(8): 613–641.
- <span id="bell-1966"></span>**[Bell, John S.](/positioning/persons/b/bell/)** (1966). [On the problem of hidden variables in quantum mechanics](https://doi.org/10.1103/RevModPhys.38.447). *Reviews of Modern Physics* 38(3): 447–452.
- <span id="bub-2010"></span>**[Bub, Jeffrey](https://en.wikipedia.org/wiki/Jeffrey_Bub)** (2010). [Von Neumann's "no hidden variables" proof: a re-appraisal](https://doi.org/10.1007/s10701-010-9480-9). *Foundations of Physics* 40: 1333–1340.
- <span id="hermann-1935"></span>**[Hermann, Grete](https://en.wikipedia.org/wiki/Grete_Hermann)** (1935). Die naturphilosophischen Grundlagen der Quantenmechanik. *Abhandlungen der Fries'schen Schule* 6: 75–152. English: [Natural-philosophical foundations of quantum mechanics](https://doi.org/10.1007/978-94-024-0970-3_15), 2016.
- <span id="langton-1984"></span>**[Langton, Christopher G.](/positioning/persons/l/langton/)** (1984). [Self-reproduction in cellular automata](https://doi.org/10.1016/0167-2789%2884%2990256-2). *Physica D: Nonlinear Phenomena* 10(1–2): 135–144.
- <span id="mermin-2018"></span>**[Mermin, N. David](https://en.wikipedia.org/wiki/N._David_Mermin)** and Rüdiger Schack (2018). [Homer nodded: von Neumann's surprising oversight](https://doi.org/10.1007/s10701-018-0197-5). *Foundations of Physics* 48(9): 1007–1020.
- <span id="myrvold-2022"></span>**Myrvold, Wayne C.** (2022). [Philosophical issues in quantum theory](https://plato.stanford.edu/entries/qt-issues/). *Stanford Encyclopedia of Philosophy* (first published 25 July 2016; substantive revision 23 March 2022).
- <span id="petz-2001"></span>**Petz, Dénes** (2001). [Entropy, von Neumann and the von Neumann entropy](https://arxiv.org/abs/math-ph/0102013). arXiv.
- <span id="sakai-2021"></span>**Sakai, Yasuhiro** (2021). [Von Neumann, Morgenstern, and *Theory of Games*: critical reassessment of zero-sum games](https://shiga-u.repo.nii.ac.jp/record/14123/files/DPE14Sakai.pdf). Discussion Paper E-14, Shiga University.
- <span id="sayama-2024"></span>**Sayama, Hiroki** and Chrystopher L. Nehaniv (2024). [Self-reproduction and evolution in cellular automata: 25 years after Evoloops](https://doi.org/10.1162/artl_a_00451). *Artificial Life* 31: 81–95.
- <span id="von-neumann-1927"></span>**von Neumann, John** (1927). Thermodynamik quantenmechanischer Gesamtheiten. *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen* 1927: 273–291.
- <span id="von-neumann-1928"></span>**von Neumann, John** (1928). [Zur Theorie der Gesellschaftsspiele](https://doi.org/10.1007/BF01448847). *Mathematische Annalen* 100: 295–320.
- <span id="von-neumann-1932"></span>**von Neumann, John** (1932). *Mathematische Grundlagen der Quantenmechanik*. Berlin: Springer (linked: the [1996 reprint](https://doi.org/10.1007/978-3-642-61409-5)).
- <span id="von-neumann-1944"></span>**von Neumann, John** and [Oskar Morgenstern](https://en.wikipedia.org/wiki/Oskar_Morgenstern) (1944). *Theory of Games and Economic Behavior*. Princeton: Princeton University Press (linked: the [60th-anniversary edition](https://doi.org/10.1515/9781400829460), 2007).
- <span id="von-neumann-1945"></span>**von Neumann, John** (1945). First draft of a report on the EDVAC (linked: the [1993 edition](https://doi.org/10.1109/85.238389) in *IEEE Annals of the History of Computing* 15(4): 27–75).
- <span id="von-neumann-1966"></span>**von Neumann, John** (1966). [*Theory of Self-Reproducing Automata*](https://archive.org/details/theoryofselfrepr00vonn_0), ed. [Arthur W. Burks](https://en.wikipedia.org/wiki/Arthur_Burks). Urbana: University of Illinois Press.

---

See also: [Bell](/positioning/persons/b/bell/) · [Wigner](/positioning/persons/w/wigner/)
