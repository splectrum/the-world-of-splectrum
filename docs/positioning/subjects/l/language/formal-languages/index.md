---
layout: default
lastmod: 2026-12-31
title: "Formal Languages and Computing"
description: "Formal languages: syntax and semantics, the languages of logic, the Chomsky hierarchy, computation, and programming languages with their types."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Language](/positioning/subjects/l/language/) > Formal languages and computing

# Formal Languages and Computing

Which rows of signs are allowed? A language is called *formal* when exact rules settle this. Take the ten digits and a colon, and let the rule be the one for clock times. Then 23:59 is in the language and 27:80 is not, and one can tell so without knowing what time is. The signs are the *alphabet*, a row of them is a *string*, and the language is the set of all strings that the rules allow.

Logicians built such languages to make proofs exact, linguists to study grammar, and engineers to give orders to machines. How do such languages stand to those that people speak?

---

## The main ideas

**Syntax and semantics.** *Syntax* says which strings are well formed, *semantics* what they mean. "3 + 4" and "7" have a different syntax and the same meaning. A calculator needs only syntax: it moves signs by rule, and the rules are so made that the result is true. Whether anything that only moves signs can understand them is asked under [John Searle](/positioning/persons/s/searle/).

**The languages of logic** were built so that every step of a proof can be checked. [Leibniz](/positioning/persons/l/leibniz/) hoped for a script in which disputes could be settled by calculation. [Gottlob Frege](/positioning/persons/f/frege/) made one for proofs ([1879](#frege-1879)). It has a sign for *all*, from which *there is* can be built, and with these the steps of a mathematical proof can be written out in full. In such a language mathematics itself was to be derived from logic ([Whitehead and Russell](#whitehead-1910), 1910–13). Which language of this kind one chooses is free, so long as its rules are stated, held [Rudolf Carnap](/positioning/persons/c/carnap/) ([1934](#carnap-1934)). This is his *principle of tolerance*.

**Formal language theory** asks how hard it is to tell whether a string is allowed. For clock times one need remember almost nothing. For brackets that must close in the right order, as in ((a)(b)), one must remember how many are open. [Noam Chomsky](/positioning/persons/c/chomsky/) ([1956](#chomsky-1956), [1959](#chomsky-1959b)) ordered grammars by the kinds of rule they allow. To each class belongs a kind of machine, from one with a fixed memory up to the Turing machine. This is the *Chomsky hierarchy*, whose four classes are called *regular* (or *finite-state*), *context-free*, *context-sensitive* and *recursively enumerable*.

**Computation** is following a finite list of exact instructions that needs no insight, as in long division. [Alonzo Church](#church-1936a) and [Alan Turing](/positioning/persons/t/turing/) ([1936](#turing-1936)) each said exactly what can be done in this way, and both showed that some questions have no such list. Turing's page tells more.

**[Natural and formal languages](/positioning/subjects/l/language/formal-languages/natural-and-formal-languages/)** are the languages people speak and those made by rule. Should an exact language replace ours, or is it a tool beside it? Can the meaning of an English sentence be calculated like that of a formula? And can one simply tell a machine in English what to do?

**[Mathematics as language](/positioning/subjects/l/language/formal-languages/mathematics-as-language/)** is an old comparison: for [Galileo](/positioning/persons/g/galileo/) the book of nature is written in mathematics. What do its signs speak about, if anything? The answers range from objects that exist by themselves to a game with signs. Does the brain treat it as a language?

**Mathematics applied to natural language.** The tools made for formal languages are also used on those that people speak. Grammar can be treated as a kind of calculation, and the meaning of a text as the range of ways in which it can go on. Both are told under [category theory of language](/positioning/subjects/c/ct/category-theory-of-language/).

---

## Programming languages

**Compilers.** A processor carries out only very small steps, written as numbers. People write in a language nearer to their own thinking, and a program, the *compiler*, translates. "Total = price × 3" is one line for a person and several steps for the machine: fetch, multiply, store ([Angius and others](#angius-2025), 2025). FORTRAN ([Backus and others](#backus-1957), 1957), made for scientific work, was one of the first such languages in wide use.

**Syntax of a programming language.** A programming language needs two descriptions, held [John Backus](#backus-1959) (1959): which programs are allowed, and what each of them means. For the first he gave a notation that was used for the language ALGOL ([Naur](#naur-1960), 1960) and is now called *Backus–Naur form*. The grammars that it can write are the context-free ones.

**Semantics of a program.** The second description can be given in more than one way. One can say what result a program gives for each input, as a formula does. Or one can say what it does to the state of the machine. [Robert Floyd](#floyd-1967) (1967) and [Tony Hoare](#hoare-1969) (1969) wrote down what must be true before a piece of program runs and what will then be true after it. In this way one can prove that a program does what it should.

**Types.** A type says what kind of thing a value is, and so what can be done with it: two prices can be added, but not a price and a name. The idea comes from logic. Russell gave expressions levels, so that none could speak about itself, for that had led to a contradiction ([Coquand](#coquand-2026), 2026). [Robin Milner](#milner-1978) (1978) showed how a machine can work out the types in a program by itself.

**Paradigms.** One can tell a machine what to do step by step (*imperative*), build a result as a formula out of formulas (*functional*), divide the work among parts that send each other messages (*object-oriented*), or say only what one wants to have (*declarative*). Floyd ([1979](#floyd-1979)) took the word *paradigm* for this from [Thomas Kuhn](/positioning/persons/k/kuhn/). A language, he held, makes some ways of working easy and others hard.

**Languages for one task** are told under [domain-specific languages](/positioning/subjects/d/domain-specific-languages/).

---

## References

- <span id="angius-2025"></span>**Angius, Nicola**, Giuseppe Primiero and Raymond Turner (2025). [The philosophy of computer science](https://plato.stanford.edu/entries/computer-science/). *Stanford Encyclopedia of Philosophy* (first published 20 August 2013; substantive revision 3 February 2025).
- <span id="backus-1957"></span>**[Backus, John W.](https://en.wikipedia.org/wiki/John_Backus)**, and colleagues (1957). [The FORTRAN automatic coding system](https://doi.org/10.1145/1455567.1455599). *Papers Presented at the Western Joint Computer Conference*, February 26–28, 1957, 188–198.
- <span id="backus-1959"></span>**[Backus, John W.](https://en.wikipedia.org/wiki/John_Backus)** (1959). [The syntax and semantics of the proposed international algebraic language of the Zurich ACM-GAMM Conference](https://softwarepreservation.computerhistory.org/ALGOL/paper/Backus-Syntax_and_Semantics_of_Proposed_IAL.pdf). *Proceedings of the International Conference on Information Processing*, Paris, June 1959. Paris: UNESCO.
- <span id="carnap-1934"></span>**[Carnap, Rudolf](/positioning/persons/c/carnap/)** (1934). *Logische Syntax der Sprache*. Vienna: Springer. English: [*The Logical Syntax of Language*](https://archive.org/details/logicalsyntaxofl0000carn). London: Kegan Paul, Trench, Trubner, 1937.
- <span id="chomsky-1956"></span>**[Chomsky, Noam](/positioning/persons/c/chomsky/)** (1956). [Three models for the description of language](https://doi.org/10.1109/TIT.1956.1056813). *IRE Transactions on Information Theory* 2(3): 113–124.
- <span id="chomsky-1959b"></span>**[Chomsky, Noam](/positioning/persons/c/chomsky/)** (1959). [On certain formal properties of grammars](https://doi.org/10.1016/S0019-9958%2859%2990362-6). *Information and Control* 2(2): 137–167.
- <span id="church-1936a"></span>**[Church, Alonzo](https://en.wikipedia.org/wiki/Alonzo_Church)** (1936a). [An unsolvable problem of elementary number theory](https://doi.org/10.2307/2371045). *American Journal of Mathematics* 58(2): 345–363.
- <span id="coquand-2026"></span>**[Coquand, Thierry](https://en.wikipedia.org/wiki/Thierry_Coquand)** (2026). [Type theory](https://plato.stanford.edu/entries/type-theory/). *Stanford Encyclopedia of Philosophy* (first published 8 February 2006; substantive revision 20 November 2026).
- <span id="floyd-1967"></span>**[Floyd, Robert W.](https://en.wikipedia.org/wiki/Robert_W._Floyd)** (1967). [Assigning meanings to programs](https://doi.org/10.1090/psapm/019/0235771). In *Mathematical Aspects of Computer Science*, Proceedings of Symposia in Applied Mathematics 19, 19–32. Providence: American Mathematical Society.
- <span id="floyd-1979"></span>**[Floyd, Robert W.](https://en.wikipedia.org/wiki/Robert_W._Floyd)** (1979). [The paradigms of programming](https://doi.org/10.1145/359138.359140). *Communications of the ACM* 22(8): 455–460. Turing Award lecture, 1978.
- <span id="frege-1879"></span>**[Frege, Gottlob](/positioning/persons/f/frege/)** (1879). [*Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens*](https://archive.org/details/11388662). Halle: Louis Nebert.
- <span id="hoare-1969"></span>**[Hoare, C. A. R.](https://en.wikipedia.org/wiki/Tony_Hoare)** (1969). [An axiomatic basis for computer programming](https://doi.org/10.1145/363235.363259). *Communications of the ACM* 12(10): 576–580.
- <span id="milner-1978"></span>**[Milner, Robin](https://en.wikipedia.org/wiki/Robin_Milner)** (1978). [A theory of type polymorphism in programming](https://doi.org/10.1016/0022-0000%2878%2990014-4). *Journal of Computer and System Sciences* 17(3): 348–375.
- <span id="naur-1960"></span>**[Naur, Peter](/positioning/persons/n/naur/)** (ed.), [John W. Backus](https://en.wikipedia.org/wiki/John_Backus), [John McCarthy](/positioning/persons/m/mccarthy-j/) and colleagues (1960). [Report on the algorithmic language ALGOL 60](https://doi.org/10.1145/367236.367262). *Communications of the ACM* 3(5): 299–314.
- <span id="turing-1936"></span>**[Turing, Alan M.](/positioning/persons/t/turing/)** (1936). [On computable numbers, with an application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230). *Proceedings of the London Mathematical Society* s2-42(1): 230–265.
- <span id="whitehead-1910"></span>**[Whitehead, Alfred North](/positioning/persons/w/whitehead/)** and [Bertrand Russell](/positioning/persons/r/russell/) (1910–13). *Principia Mathematica*, 3 volumes. Cambridge: Cambridge University Press.
