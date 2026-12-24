---
layout: default
lastmod: 2026-12-24
title: "Claude Shannon (1916–2001)"
description: "Claude Shannon, founder of information theory: the bit, entropy, source coding, channel capacity, redundancy, switching circuits and perfect secrecy."
summary: 'Claude Shannon was the American mathematician and engineer who founded *information theory* in 1948. He made information a quantity, measured in *bits*: the less a message was to be expected, the more information it carries, whatever it may mean. From this he proved how far messages can be shortened without loss (*source coding theorem*) and how fast they can be sent through a noisy channel almost without error (*channel capacity*). Earlier he had shown that circuits of switches follow the algebra of logic, on which the design of digital circuits rests.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Shannon

# Claude Shannon (1916–2001)

{% include person-summary.html %}

[Shannon](https://en.wikipedia.org/wiki/Claude_Shannon) was born in Petoskey, Michigan, in 1916. He studied mathematics and electrical engineering at the University of Michigan and took his master's degree and his doctorate at the Massachusetts Institute of Technology in 1940. From 1941 he worked at Bell Laboratories, during the war on secrecy systems. From 1958 to 1978 he was professor at MIT. He also built machines for pleasure, among them a mechanical mouse that found its way through a maze. He died in Medford, Massachusetts, in 2001 ([obituary](https://news.mit.edu/2001/shannon)).

---

## Information theory

**Information as a quantity.** What counts for sending a message is not what it means, but which other messages could have come in its place and how probable they were. This is the starting point of ["A mathematical theory of communication"](#shannon-1948) (1948). The less a message was to be expected, the more information it carries. In the same way one can measure how much one thing tells about another, as the signal received does about the signal sent (now called *mutual information*). The unit is the *bit*, the information in one toss of a fair coin; the word was suggested by John Tukey. Harry Nyquist and Ralph Hartley had prepared the way, Shannon wrote on his first page. For the idea of treating communication as a matter of statistics he thanked [Norbert Wiener](/positioning/persons/w/wiener/).

**Meaning set aside.** Messages often have a meaning, Shannon wrote, but "these semantic aspects of communication are irrelevant to the engineering problem" ([1948](#shannon-1948)). What matters is that the message is "one selected from a set of possible messages". [Warren Weaver](#weaver-1949) later set the theory in a wider frame of three levels: how accurately signs are transmitted, how precisely they carry the meaning, and how the meaning affects conduct. The theory answers the first. More is told under [signals and codes](/positioning/subjects/l/language/information/signals-and-codes/).

**The model of communication** has five parts ([1948](#shannon-1948)). A *source* chooses a message, a *transmitter* turns it into a signal, the signal passes through a *channel*, where *noise* may disturb it, and a *receiver* turns it back into a message for its *destination*.

**The entropy of a source** is the information that it gives on the average for each symbol: *H* = −Σ *p* log *p*, where *p* is the probability of each symbol, if the symbols do not depend on those before them. It measures how uncertain one is about what comes next. The more uncertain one was, the more one learns. Entropy is greatest when all symbols are equally likely, and nothing when the next one is certain. Shannon took the name from physics, since the formula has the form that [entropy](/positioning/subjects/e/entropy/) has in [statistical mechanics](/positioning/subjects/t/thermodynamics/) with [Josiah Willard Gibbs](/positioning/persons/g/gibbs/), and he pointed to [Ludwig Boltzmann](/positioning/persons/b/boltzmann/) ([1948](#shannon-1948)). The story that [John von Neumann](/positioning/persons/v/von-neumann/) advised him to take it was printed in [1971](#tribus-1971); Shannon himself did not think that it had been so, as is told under [entropy](/positioning/subjects/e/entropy/). Whether the two entropies are one and the same thing is disputed ([what entropy is](/positioning/subjects/t/thermodynamics/what-entropy-is/)).

**The source coding theorem** says how far messages can be shortened without loss. On the average one needs about as many bits for each symbol as the source has entropy, and never fewer ([1948](#shannon-1948)). This is the limit for *lossless compression*.

**Channel capacity** is the highest rate at which a channel can carry information reliably. Below this rate one can code messages so that errors become as rare as one likes, even if the channel is noisy, and above it one cannot (*noisy-channel coding theorem*, [1948](#shannon-1948)). Shannon proved that such codes exist, but not how to make them. The first practical codes that come close to the limit, the [turbo codes](https://en.wikipedia.org/wiki/Turbo_code), were published only in 1993.

**Redundancy** is the part of a message that the structure of the language settles in advance. For this reason one can often read a text in which letters are missing. Shannon put the redundancy of written English at about half, looking at stretches of some eight letters ([1948](#shannon-1948)), and at about three quarters, with up to a hundred letters in view ([1951](#shannon-1951)).

---

## Circuits, secrecy and machines

**Switching circuits and logic.** Circuits of switches follow the algebra of logic that George Boole had set up, Shannon showed in his master's thesis (written in 1937, [printed in 1938](#shannon-1938)). A switch is open or closed, as a sentence is true or false. So circuits can be calculated and simplified on paper. The design of digital circuits rests on this.

**Perfect secrecy** is reached when an intercepted text tells the enemy nothing new about the message. Shannon proved in [1949](#shannon-1949a) that this is possible, but that it needs at least as many keys as there are messages. For other ciphers he named two ways to make the statistics of a language useless to the enemy. *Diffusion* spreads them over long stretches of text, and *confusion* makes their connection with the key hard to follow.

**Computer chess and artificial intelligence.** In [1950](#shannon-1950) Shannon described how a computer could play chess. He was one of the four who proposed the summer project at Dartmouth on artificial intelligence ([1955](#mccarthy-1955)), and with [John McCarthy](/positioning/persons/m/mccarthy-j/) he edited [*Automata Studies*](#shannon-1956) (1956).

---

## References

- <span id="mccarthy-1955"></span>**[McCarthy, John](/positioning/persons/m/mccarthy-j/)**, [Marvin L. Minsky](https://en.wikipedia.org/wiki/Marvin_Minsky), [Nathaniel Rochester](https://en.wikipedia.org/wiki/Nathaniel_Rochester_(computer_scientist)) and Claude E. Shannon (1955). [A proposal for the Dartmouth Summer Research Project on Artificial Intelligence](http://www-formal.stanford.edu/jmc/history/dartmouth/dartmouth.html). 31 August 1955.
- <span id="shannon-1938"></span>**Shannon, Claude E.** (1938). [A symbolic analysis of relay and switching circuits](https://doi.org/10.1109/T-AIEE.1938.5057767). *Transactions of the American Institute of Electrical Engineers* 57(12): 713–723.
- <span id="shannon-1948"></span>**Shannon, Claude E.** (1948). [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal* 27(3): 379–423 (July) and [27(4): 623–656](https://doi.org/10.1002/j.1538-7305.1948.tb00917.x) (October).
- <span id="shannon-1949a"></span>**Shannon, Claude E.** (1949). [Communication theory of secrecy systems](https://doi.org/10.1002/j.1538-7305.1949.tb00928.x). *Bell System Technical Journal* 28(4): 656–715.
- <span id="shannon-1950"></span>**Shannon, Claude E.** (1950). [Programming a computer for playing chess](https://doi.org/10.1080/14786445008521796). *Philosophical Magazine* 41(314): 256–275.
- <span id="shannon-1951"></span>**Shannon, Claude E.** (1951). [Prediction and entropy of printed English](https://doi.org/10.1002/j.1538-7305.1951.tb01366.x). *Bell System Technical Journal* 30(1): 50–64.
- <span id="shannon-1956"></span>**Shannon, Claude E.** and [John McCarthy](/positioning/persons/m/mccarthy-j/) (eds) (1956). [*Automata Studies*](https://doi.org/10.1515/9781400882618). Annals of Mathematics Studies 34. Princeton: Princeton University Press.
- <span id="tribus-1971"></span>**[Tribus, Myron](https://en.wikipedia.org/wiki/Myron_Tribus)** and Edward C. McIrvine (1971). [Energy and information](https://doi.org/10.1038/scientificamerican0971-179). *Scientific American* 225(3): 179–188.
- <span id="weaver-1949"></span>**[Weaver, Warren](https://en.wikipedia.org/wiki/Warren_Weaver)** (1949). [Recent contributions to the mathematical theory of communication](https://archive.org/details/mathematicaltheo00shan). In Claude E. Shannon and Warren Weaver, *The Mathematical Theory of Communication*. Urbana: University of Illinois Press.
