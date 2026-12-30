---
layout: default
lastmod: 2026-12-30
title: "Andrey Kolmogorov (1903–1987)"
description: "Andrey Kolmogorov: the axioms of probability, the logic of problems, turbulence, KAM theory, entropy, complexity and randomness."
summary: "Andrey Kolmogorov was a Russian mathematician who gave probability its axioms, and measured how complex a thing is by the shortest program that produces it."
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Kolmogorov

# Andrey Kolmogorov (1903–1987)

{% include person-summary.html %}

[Kolmogorov](https://en.wikipedia.org/wiki/Andrey_Kolmogorov) was born in Tambov in 1903. He went to Moscow University in 1920, did research under Nikolai Luzin and became professor there in 1931 and a member of the Academy in 1939. He died in Moscow in 1987 ([MacTutor](#oconnor-1999)).

---

## Probability

**The axioms of probability.** Kolmogorov laid down a few rules, from which the rest follows. Each event gets a number from nought to one, the certain event gets one, and for events that exclude each other the numbers add, even for infinitely many of them ([1933](#kolmogorov-1933)). This made probability part of *measure theory*, the general theory of size ([Alan Hájek](#hajek-2023)), and answered part of the sixth problem of [David Hilbert](/positioning/persons/h/hilbert/), who had asked for axioms of this kind ([MacTutor](#oconnor-1999)).

**Probability and experience.** The axioms do not say what the numbers mean. Kolmogorov tied them to experience in two ways. Over many trials the frequency will differ very little from the probability. And what is very improbable will practically not happen in a single trial ([1933](#kolmogorov-1933)).

**Markov processes and prediction.** Many things change by chance from moment to moment. Kolmogorov laid the foundations for the study of such processes where time runs on without steps and the future depends only on the present state (*Markov processes*) ([1931](#kolmogorov-1931); [Paul Vitányi](#vitanyi-2007)). He also showed how best to continue a series that varies by chance, when its average behaviour is known ([1941b](#kolmogorov-1941b)). [Norbert Wiener](/positioning/persons/w/wiener/) found the same independently.

---

## Complexity

**Kolmogorov complexity** of a text is the length of the shortest program that prints it. A million ones are simple, while an irregular series must be written out ([1965](#kolmogorov-1965); [Marcus Hutter](#hutter-2007)). The choice of computer makes only a limited difference, but no general method computes the number. Ray Solomonoff had the idea earlier, and Gregory Chaitin reached it independently ([Pieter Adriaans](#adriaans-2023)). The debate on [assembly theory](/positioning/subjects/a/assembly-theory/) turns on this measure.

**Randomness.** A series of signs is random if it has no description shorter than itself ([Vitányi](#vitanyi-2007)). The axioms of probability cannot say this of a single series ([Hutter](#hutter-2007)).

**Complexity and entropy.** [Claude Shannon](/positioning/persons/s/shannon/)'s entropy belongs to a source: it says how much its messages tell us on average. Kolmogorov complexity belongs to a single text. Still the two come close. For simple sources the average complexity of the messages is nearly the same as the entropy ([Peter Grünwald and Vitányi](#grunwald-2004)). More is told under [entropy](/positioning/subjects/e/entropy/).

---

## Motion

**Turbulence.** Large eddies in a fluid pass their energy to smaller ones until friction uses it up. In between, he assumed, the small motions follow the same statistics in every flow, and look alike at every scale ([1941a](#kolmogorov-1941)). The likeness at every scale is not exact, but his theory still gives the concepts with which turbulence is understood ([Roberto Benzi and Uriel Frisch](#benzi-2010)).

**KAM theory**, named after Kolmogorov, Arnold and Moser, asks whether a regular motion survives a small disturbance, a question that came from the motion of the planets round the sun. Most such motions do survive, slightly changed in shape, if certain conditions are met. Kolmogorov argued this in [1954](#kolmogorov-1954). Vladimir Arnold gave the first detailed proof, and Jürgen Moser showed that it holds more widely ([Luigi Chierchia and John Mather](#chierchia-2010)).

**Kolmogorov–Sinai entropy** measures how much that is new a moving system shows at each step ([1958](#kolmogorov-1958)). Yakov Sinai gave the general definition. The measure was meant to separate chance from fixed rules, but some systems with fixed rules also bring something new at every step ([Sinai](#sinai-2009)).

---

## Logic and functions

**The logic of problems.** Kolmogorov read *intuitionistic logic*, which does without the *excluded middle*, the law that either a statement or its denial holds, as a logic of problems and not of statements. *a implies b* then means: solve *b*, given a solution of *a* ([1932](#kolmogorov-1932)). With the accounts of [Brouwer](/positioning/persons/b/brouwer/) and Heyting this is now called the *BHK interpretation* ([Mark van Atten](#van-atten-2022)). In 1925 he had given this logic its first, partial, formal system ([1925](#kolmogorov-1925)).

**The Kolmogorov–Arnold theorem.** To multiply two numbers one can do with adding, subtracting and squaring, and squaring needs only one number at a time. Kolmogorov and Arnold showed that something like this holds in general. Every continuous function of several variables can be built from addition and from continuous functions of one variable. The result bears on the thirteenth of Hilbert's problems ([Vitányi](#vitanyi-2007)).

---

## Criticism

**Countable additivity** is the rule that the numbers add even for infinitely many events. Bruno de Finetti, for whom probability is a degree of belief, rejected it, and some systems do without it. Kolmogorov himself wrote that he chose it arbitrarily, for models that idealise what happens ([Alan Hájek](#hajek-2023)).

---

## References

- <span id="adriaans-2023"></span>**Adriaans, Pieter** (2023). [Information](https://plato.stanford.edu/entries/information/). *Stanford Encyclopedia of Philosophy* (first published 26 October 2012; substantive revision 1 November 2023).
- <span id="benzi-2010"></span>**Benzi, Roberto** and [Uriel Frisch](https://en.wikipedia.org/wiki/Uriel_Frisch) (2010). [Turbulence](https://doi.org/10.4249/scholarpedia.3439). *Scholarpedia* 5(3): 3439.
- <span id="chierchia-2010"></span>**[Chierchia, Luigi](https://en.wikipedia.org/wiki/Luigi_Chierchia)** and [John N. Mather](https://en.wikipedia.org/wiki/John_N._Mather) (2010). [Kolmogorov-Arnold-Moser theory](https://doi.org/10.4249/scholarpedia.2123). *Scholarpedia* 5(9): 2123.
- <span id="grunwald-2004"></span>**Grünwald, Peter** and Paul Vitányi (2004). [Shannon information and Kolmogorov complexity](https://arxiv.org/abs/cs/0410002). arXiv.
- <span id="hajek-2023"></span>**Hájek, Alan** (2023). [Interpretations of probability](https://plato.stanford.edu/entries/probability-interpret/). *Stanford Encyclopedia of Philosophy* (first published 21 October 2002; substantive revision 16 November 2023).
- <span id="hutter-2007"></span>**[Hutter, Marcus](https://en.wikipedia.org/wiki/Marcus_Hutter)** (2007). [Algorithmic information theory](https://doi.org/10.4249/scholarpedia.2519). *Scholarpedia* 2(3): 2519.
- <span id="kolmogorov-1925"></span>**Kolmogorov, Andrey N.** (1925). O principe tertium non datur. *Matematicheskii Sbornik* 32: 646–667. English: "On the principle of excluded middle", in Jean van Heijenoort (ed.), *From Frege to Gödel*, 416–437. Cambridge, MA: Harvard University Press, 1967. As reported in van Atten (2022).
- <span id="kolmogorov-1931"></span>**Kolmogorov, Andrey N.** (1931). [Über die analytischen Methoden in der Wahrscheinlichkeitsrechnung](https://doi.org/10.1007/BF01457949). *Mathematische Annalen* 104(1): 415–458.
- <span id="kolmogorov-1932"></span>**Kolmogorov, Andrey N.** (1932). [Zur Deutung der intuitionistischen Logik](https://doi.org/10.1007/BF01186549). *Mathematische Zeitschrift* 35: 58–65. English in Paolo Mancosu (ed.), *From Brouwer to Hilbert*, 328–334. New York: Oxford University Press, 1998. As reported in van Atten (2022).
- <span id="kolmogorov-1933"></span>**Kolmogorov, Andrey N.** (1933). [*Grundbegriffe der Wahrscheinlichkeitsrechnung*](https://doi.org/10.1007/978-3-642-49888-6). Berlin: Springer. English: *Foundations of the Theory of Probability*, translation edited by Nathan Morrison. New York: Chelsea, 1950. Read in the [University of Florida library scan](https://archive.org/details/foundationsofthe00kolm) of the 1950 edition, pp. v, 1–4 and 15.
- <span id="kolmogorov-1941"></span>**Kolmogorov, Andrey N.** (1941a). The local structure of turbulence in incompressible viscous fluid for very large Reynolds numbers. *Doklady Akademii Nauk SSSR* 30. English: [*Proceedings of the Royal Society A* 434 (1991): 9–13](https://doi.org/10.1098/rspa.1991.0075).
- <span id="kolmogorov-1941b"></span>**Kolmogorov, Andrey N.** (1941b). [Interpolation und Extrapolation von stationären zufälligen Folgen](https://www.mathnet.ru/eng/im3775). *Izvestiya Akademii Nauk SSSR, Seriya Matematicheskaya* 5(1): 3–14.
- <span id="kolmogorov-1954"></span>**Kolmogorov, Andrey N.** (1954). On the conservation of conditionally periodic motions under small perturbation of the Hamiltonian. *Doklady Akademii Nauk SSSR* 98: 527–530. As reported in Chierchia and Mather (2010).
- <span id="kolmogorov-1958"></span>**Kolmogorov, Andrey N.** (1958). New metric invariant of transitive dynamical systems and endomorphisms of Lebesgue spaces. *Doklady Akademii Nauk SSSR* 119(5): 861–864. As reported in Sinai (2009).
- <span id="kolmogorov-1965"></span>**Kolmogorov, Andrey N.** (1965). [Three approaches to the definition of the concept "quantity of information"](https://www.mathnet.ru/php/archive.phtml?wshow=paper&jrnid=ppi&paperid=68&option_lang=eng). *Problemy Peredachi Informatsii* 1(1): 3–11 (in Russian). English: [Three approaches to the quantitative definition of information](https://doi.org/10.1080/00207166808803030), *International Journal of Computer Mathematics* 2 (1968): 157–168.
- <span id="oconnor-1999"></span>**O'Connor, J. J.** and [E. F. Robertson](https://en.wikipedia.org/wiki/E._F._Robertson) (1999). [Andrei Nikolaevich Kolmogorov](https://mathshistory.st-andrews.ac.uk/Biographies/Kolmogorov/). *MacTutor History of Mathematics Archive*, University of St Andrews (last update January 1999).
- <span id="sinai-2009"></span>**[Sinai, Yakov](https://en.wikipedia.org/wiki/Yakov_Sinai)** (2009). [Kolmogorov-Sinai entropy](https://doi.org/10.4249/scholarpedia.2034). *Scholarpedia* 4(3): 2034.
- <span id="van-atten-2022"></span>**van Atten, Mark** (2022). [The development of intuitionistic logic](https://plato.stanford.edu/entries/intuitionistic-logic-development/). *Stanford Encyclopedia of Philosophy* (first published 10 July 2008; substantive revision 4 May 2022).
- <span id="vitanyi-2007"></span>**[Vitányi, Paul M. B.](https://en.wikipedia.org/wiki/Paul_Vit%C3%A1nyi)** (2007). [Andrey Nikolaevich Kolmogorov](https://doi.org/10.4249/scholarpedia.2798). *Scholarpedia* 2(2): 2798. First printed as an obituary in 1988.
