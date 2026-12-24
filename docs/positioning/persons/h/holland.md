---
layout: default
lastmod: 2026-12-23
title: "John Holland (1929–2015)"
description: "John Holland, computer scientist: designs that mate, building blocks, rules that compete, patterns in chess, and how his idea was tested."
summary: 'A computer scientist and complex-systems researcher at Michigan and the Santa Fe Institute. *Adaptation in Natural and Artificial Systems* (1975) formalised the genetic algorithm and the schema theorem; later came classifier systems, internal models, the CAS framework of *Hidden Order*, and emergence.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Holland

# John Holland (1929–2015)

[John Holland](https://www.santafe.edu/news/item/in-memoriam-john-holland/), the computer scientist who let programs evolve, was born in 1929. He studied at MIT, and in the 1950s he worked at IBM on a computer model of how nerve cells learn. His doctorate at the University of Michigan, in 1959, was one of the first in computer science anywhere. He taught there for more than fifty years, both psychology and computer science, and also worked at the Santa Fe Institute. He died in Ann Arbor in 2015.

---

## Breeding solutions

**The question.** Animals and plants, the defences of the body, minds and markets have something in common. They adapt to surroundings that keep changing. Holland wanted one theory for all of them. It could not be a theory of rest. A system that has come to rest was for him as good as dead.

**The turbine.** Suppose one has to design the turbine of a jet engine. More than a hundred quantities can be chosen, and each depends on others. One cannot try everything. Holland's way, from [*Adaptation in Natural and Artificial Systems*](#holland-1975) (1975), is this. Write down many designs, each as a row of ones and zeros. Test them all. Let the better ones mate: cut two rows at the same place and exchange the ends. Now and then change a single sign. Then test the new ones, and so on. This is a *genetic algorithm*. Holland [reports](#holland-1992) how others tried it on a turbine. An engineer working alone took eight weeks. With a program that knew the rules of the trade, the gain was twice as large in less than a day. With a genetic algorithm added, it was three times as large after two days.

**Why mate?** Others had tried to imitate evolution by small random changes alone. For Holland these are only an insurance, so that not all become alike. The progress comes from mating.

**What is passed on?** Here he sees a riddle. An outstanding parent never comes back, not even an Einstein. In every child the row is cut and mixed anew. So what is handed down? It is short pieces, he [answers](#holland-2012b). A short piece is seldom cut through. If rows that contain a certain piece do well, there will be more rows with this piece in the next generation. In this way good pieces spread, and larger good pieces are put together from them. He calls them *building blocks*. Each row contains very many such pieces. So when one tests a few thousand rows, one tests far more pieces at the same time.

**Known or new.** Someone who plays chess knows a way of opening that works. Should he go on with it, or try something new and perhaps lose? If he only uses what works, he will never find anything new. If he only tries out, he gets nothing from what he has found. Every system that adapts has to find a measure between the two.

---

## Rules that compete

**How does one know a dog?** A rule for dogs could be a list: hairy, slobbers, barks and chases sticks, yes; made of metal, speaks Urdu and has credit cards, no. Such a rule is a guess about the world. A system has many, and they need not agree. They compete, and those that lead to success become stronger. From the strong ones new rules are bred. A system of this kind can deal with something it has never met, for some of its rules will fit.

**Who gets the reward?** In a game of chess many moves prepare the one that wins. Only the last one brings success. So each rule passes on a part of what it has earned to those that made its success possible. He called this the *bucket brigade*. With three colleagues he applied these ideas to how people learn, in [*Induction*](#holland-1986) (1986).

**Models inside.** Rules for what follows on what are a picture of the world. With them one can be prepared for what is to come. A person who thinks ahead has such an *internal model*. But so does a bacterium that swims to where there is more food. It does not know that it has one.

---

## Many that adapt to each other

In a market everybody watches the others, and changes what he does when they change. It is so with the animals of a forest too, and with the defences of the body. In [*Hidden Order*](#holland-1995) (1995) he calls this a *complex adaptive system*. The parts carry marks by which they know each other. They form groups, and the groups form larger ones. People come and go, and yet the economy remains. To think about this he built a small world in the computer, *Echo*. Creatures with such marks fight, trade and mate in it. It was not meant to predict anything. It was a thought experiment.

---

## More than the rules

**Chess again.** Chess has only a few rules. Nobody can count the games that follow from them. In these games certain patterns come back again and again, the pin for example, or the gambit. A good player thinks in such patterns. They never break a rule. But one does not find them by adding up how each piece may move. Holland calls them *emergent* ([2007](#holland-2007)).

So has he given up explaining the large from the small? No. In [*Emergence*](#holland-1998) (1998) he says that emergence is almost the reverse side of reduction. One looks for a few simple rules from which the whole comes about. And when patterns last, one can often describe them by simpler laws of their own, one level higher.

---

## Critics

**The royal road.** Do building blocks really do the work? Holland took part in the test himself, with [Melanie Mitchell and Stephanie Forrest](#mitchell-1993b) (1993). The year before, they had made up a problem that consists of nothing but building blocks. There the genetic algorithm should be at its best. A much simpler program changed one sign at a time and kept what did no harm. It was about ten times faster. They also found the reason. When a good piece spreads, the useless signs next to it are carried along. In this way good pieces elsewhere are lost. They then worked out how an ideal version would win, and what a real one needs to come near it. How far real systems follow Holland's principles was still disputed, [Forrest and Mitchell](#forrest-2016) wrote in 2016.

**Does Echo do what the theory says?** [Richard Smith and Mark Bedau](#smith-2000) (2000) ran it. The creatures did not form groups that formed larger groups. Marks and models were there, but only because they had been built in. They do not conclude that the theory is wrong. It shows that we do not yet understand it well.

**What is emergent?** [Cosma Shalizi](#shalizi-1998) (1998) misses a definition, and Holland admits that he has none. And among all the descriptions of a higher level that are possible, how does one find the right one? The book does not say.

---

## References

- <span id="forrest-2016"></span>**[Forrest, Stephanie](https://en.wikipedia.org/wiki/Stephanie_Forrest)** and [Melanie Mitchell](/positioning/persons/m/mitchell/) (2016). [Adaptive computation: the multidisciplinary legacy of John H. Holland](https://doi.org/10.1145/2964342). *Communications of the ACM* 59(8): 58–63.
- <span id="holland-1975"></span>**Holland, John H.** (1975). [*Adaptation in Natural and Artificial Systems*](https://doi.org/10.7551/mitpress/1090.001.0001). Ann Arbor: University of Michigan Press (linked: the MIT Press reissue, 1992).
- <span id="holland-1986"></span>**Holland, John H.**, [Keith J. Holyoak](https://en.wikipedia.org/wiki/Keith_Holyoak), [Richard E. Nisbett](https://en.wikipedia.org/wiki/Richard_E._Nisbett) and [Paul R. Thagard](https://en.wikipedia.org/wiki/Paul_Thagard) (1986). [*Induction: Processes of Inference, Learning, and Discovery*](https://doi.org/10.7551/mitpress/3729.001.0001). Cambridge, MA: MIT Press.
- <span id="holland-1992"></span>**Holland, John H.** (1992). [Genetic algorithms](https://doi.org/10.1038/scientificamerican0792-66). *Scientific American* 267(1): 66–72.
- <span id="holland-1995"></span>**Holland, John H.** (1995). *Hidden Order: How Adaptation Builds Complexity*. Reading, MA: Addison-Wesley.
- <span id="holland-1998"></span>**Holland, John H.** (1998). *Emergence: From Chaos to Order*. Reading, MA: Addison-Wesley.
- <span id="holland-2007"></span>**Holland, John H.** (2007). [Emergence: questions and answers](https://www.pbs.org/wgbh/nova/article/holland-emergence). *NOVA*, PBS.
- <span id="holland-2012b"></span>**Holland, John H.** (2012). [Genetic algorithms](http://www.scholarpedia.org/article/Genetic_algorithms). *Scholarpedia* 7(12): 1482.
- <span id="mitchell-1993b"></span>**[Mitchell, Melanie](/positioning/persons/m/mitchell/)**, John H. Holland and [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) (1993). [When will a genetic algorithm outperform hill climbing?](https://proceedings.neurips.cc/paper/1993/file/ab88b15733f543179858600245108dd8-Paper.pdf) *Advances in Neural Information Processing Systems* 6.
- <span id="shalizi-1998"></span>**[Shalizi, Cosma](https://en.wikipedia.org/wiki/Cosma_Shalizi)** (1998). [Review of *Emergence: From Chaos to Order*](https://bactra.org/reviews/holland-on-emergence/). *The Bactra Review*.
- <span id="smith-2000"></span>**Smith, Richard M.** and [Mark A. Bedau](/positioning/persons/b/bedau/) (2000). [Is Echo a complex adaptive system?](https://doi.org/10.1162/106365600568248) *Evolutionary Computation* 8(4): 419–442.

---

See also: [Complex adaptive systems](/positioning/subjects/c/complex-adaptive-systems/) · [Evolutionary computation](/positioning/subjects/e/evolution/evolutionary-computation/)
