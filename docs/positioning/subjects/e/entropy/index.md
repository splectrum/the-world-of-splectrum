---
layout: default
lastmod: 2026-12-26
title: "Entropy"
description: "Entropy in thermodynamics, statistical mechanics, information theory, dynamical systems, ecology and economics, and whether it is one idea."
index_name: "Entropy"
field: "physics, information theory, mathematics"
summary: "Entropy is a quantity that in physics grows with the number of arrangements of the smallest parts that look the same, and in information theory measures how uncertain a message is. Many other fields use the word as well."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Entropy

# Entropy

{% include subject-summary.html %}

The word *entropy* belongs first to physics, where Rudolf Clausius coined it in 1865. [Claude Shannon](/positioning/persons/s/shannon/) took it into information theory in 1948, and mathematics, ecology and economics have it too. Whether its uses are one idea is disputed. What is disputed about it in physics is told under [thermodynamics](/positioning/subjects/t/thermodynamics/what-entropy-is/).

---

## The word

[Rudolf Clausius](#clausius-1865) coined it in 1865 from the Greek *tropē*, a transformation, and made it "as similar as possible to the word energy" (tr. W. F. Magie), since the two quantities are so nearly related. [Claude Shannon](/positioning/persons/s/shannon/) ([1948](#shannon-1948)) took it over for messages, his formula having the form of one in statistical mechanics. [John von Neumann](/positioning/persons/v/von-neumann/) is said to have advised him to use the word, since "nobody knows what entropy really is, so in a debate you will always have the advantage" ([Myron Tribus and Edward McIrvine](#tribus-1971), 1971); asked in 1982, Shannon did not think it had been so.

---

## Thermodynamics and statistical mechanics

**Clausius entropy** changes by the heat that goes into a body divided by the temperature at which it goes in. The **second law of thermodynamics** says that the entropy of an isolated system never falls; so heat passes by itself only from the warmer body to the colder, and the law is linked with the direction of time.

**Boltzmann and Gibbs.** In **statistical mechanics** a state as we observe it, a *macrostate*, can be realised by many arrangements of the smallest parts, its *microstates*. For [Ludwig Boltzmann](/positioning/persons/b/boltzmann/) entropy grows with their number: on his account a drop of ink spreads because there are far more ways for it to be spread than to stay together. The second law then becomes a law of probability: a fall is not impossible, only extremely improbable. [J. Willard Gibbs](/positioning/persons/g/gibbs/) gave the entropy of a probability distribution over microstates, of the same form as Shannon's measure.

**Von Neumann entropy** is its quantum counterpart ([1927](#von-neumann-1927)). It is zero if the state is known exactly. If the joint state of two particles is known exactly, the entropy of each by itself measures how far they are *entangled* (**entanglement entropy**; [Vlatko Vedral](#vedral-2002) explains it).

**Black hole entropy**, the *Bekenstein–Hawking* entropy, grows with the area of a black hole's surface ([Jacob Bekenstein](#bekenstein-2008)). Whether it is the same quantity, literally or by analogy, is disputed; see [black holes](/positioning/subjects/t/thermodynamics/black-holes/).

---

## Information theory

**Shannon entropy**, H = −Σ p log p, where p is the probability of each symbol, is the average amount of information, or uncertainty, in what a source sends: a fair coin gives one *bit* a toss, a coin that always falls heads nothing. What a message means does not enter.

**Kolmogorov complexity**, after [Andrey Kolmogorov](/positioning/persons/k/kolmogorov/), is the length of the shortest description of a single text. A thousand noughts can be described in a few words, a thousand tosses of a coin mostly only by writing them out. For simple sources its average agrees with Shannon's measure ([Peter Grünwald and Paul Vitányi](#grunwald-2004)).

---

## The maximum entropy principle

The **maximum entropy principle** of [Edwin Jaynes](#jaynes-1957) (1957) says that one should assume no more than one knows: among the probability distributions that fit what is known, take the one with the largest entropy. He built statistical mechanics on it. Entropy then concerns what we know, and not the world alone. Whether this is right is disputed ([Roman Frigg and Charlotte Werndl](#frigg-2023)).

---

## Dynamical systems

**Kolmogorov–Sinai entropy** measures how much each new observation of a system adds to what could be known from the earlier ones ([Kolmogorov](#kolmogorov-1958) and Yakov Sinai). A clock adds nothing; some systems that follow fixed rules add something at every step (often taken as a mark of *chaos*). [Donald Ornstein](#ornstein-1970) (1970) proved that two random processes of the kind called Bernoulli shifts, such as endless coin tossing, are *isomorphic*, one translatable into the other, if they have the same entropy. **Topological entropy** counts how fast the number of different courses grows, and asks nothing about their probability.

---

## Ecology, biology, economics

**Diversity.** The *Shannon index* is used to measure the diversity of species. [Lou Jost](#jost-2006) (2006) proposes to convert it into an *effective number of species*, the number of equally common species that would give the same value, since the index itself can hide a great loss ([Tom Leinster](#leinster-2021) goes through examples). [Stuart Hurlbert](#hurlbert-1971) (1971) held that the word *diversity* had lost its meaning.

**Sequence logos** show, as columns of letters, how much is fixed at each place in a stretch of genetic material, in bits ([Thomas Schneider and Michael Stephens](#schneider-1990), 1990).

**The Theil index** of inequality, of 1967, is largest when incomes are most unequal, and can be divided into inequality between groups and within them ([Pedro Conceição and Pedro Ferreira](#conceicao-2000)).

**Economics and the second law.** An economy takes ordered material and leaves waste that can never wholly be recovered, argued [Nicholas Georgescu-Roegen](#georgescu-roegen-1971) (1971); with enough energy it can, replies [Robert Ayres](#ayres-1999) (1999).

---

## One idea or several?

[Frigg and Werndl](#frigg-2011) (2011) find that the notions they compare can be understood as kinds of information, except thermodynamic and topological entropy, and that "different notions of entropy have different meanings and play different roles". After Mary Hesse they distinguish a *formal analogy*, the same formula, from a *material* one, something shared beyond it.

**Why the same formula?** Four conditions on a measure of uncertainty, the **Shannon–Khinchin axioms**, leave only Shannon's. If the fourth, on how the uncertainty of a whole is made up from that of its parts, is dropped, others are possible ([Rudolf Hanel and Stefan Thurner](#hanel-2011), 2011). One is **Tsallis entropy** ([1988](#tsallis-1988)), meant for systems whose parts all act on one another, in which a number *q* sets how far it departs from Shannon's. Critics object that systems that differ in *q* can then have no common temperature ([Michael Nauenberg](#nauenberg-2003), 2003), and that it brings into the result biases that the data do not warrant ([Steve Pressé and others](#presse-2013), 2013).

---

## References

- <span id="ayres-1999"></span>**Ayres, Robert U.** (1999). [The second law, the fourth law, recycling and limits to growth](https://doi.org/10.1016/S0921-8009(98)00098-6). *Ecological Economics* 29(3): 473–483.
- <span id="bekenstein-2008"></span>**Bekenstein, Jacob D.** (2008). [Bekenstein-Hawking entropy](https://doi.org/10.4249/scholarpedia.7375). *Scholarpedia* 3(10): 7375.
- <span id="clausius-1865"></span>**[Clausius, Rudolf](https://en.wikipedia.org/wiki/Rudolf_Clausius)** (1865). [Ueber verschiedene für die Anwendung bequeme Formen der Hauptgleichungen der mechanischen Wärmetheorie](https://doi.org/10.1002/andp.18652010702). *Annalen der Physik* 201(7): 353–400. Quoted in the translation of W. F. Magie, *A Source Book in Physics*, 1935.
- <span id="conceicao-2000"></span>**Conceição, Pedro** and Pedro Ferreira (2000). [The young person's guide to the Theil index: suggesting intuitive interpretations and exploring analytical applications](https://utip.lbj.utexas.edu/papers/utip_14.pdf). UTIP Working Paper 14. University of Texas at Austin.
- <span id="frigg-2011"></span>**[Frigg, Roman](https://en.wikipedia.org/wiki/Roman_Frigg)** and [Charlotte Werndl](https://en.wikipedia.org/wiki/Charlotte_Werndl) (2011). [Entropy: a guide for the perplexed](https://doi.org/10.1093/acprof:oso/9780199577439.003.0005). In Claus Beisbart and Stephan Hartmann (eds), *Probabilities in Physics*, 115–142. Oxford: Oxford University Press.
- <span id="frigg-2023"></span>**[Frigg, Roman](https://en.wikipedia.org/wiki/Roman_Frigg)** and [Charlotte Werndl](https://en.wikipedia.org/wiki/Charlotte_Werndl) (2023). [Philosophy of statistical mechanics](https://plato.stanford.edu/entries/statphys-statmech/). *Stanford Encyclopedia of Philosophy* (first published 10 January 2023).
- <span id="georgescu-roegen-1971"></span>**[Georgescu-Roegen, Nicholas](https://en.wikipedia.org/wiki/Nicholas_Georgescu-Roegen)** (1971). [*The Entropy Law and the Economic Process*](https://doi.org/10.4159/harvard.9780674281653). Cambridge, MA: Harvard University Press.
- <span id="grunwald-2004"></span>**Grünwald, Peter** and Paul Vitányi (2004). [Shannon information and Kolmogorov complexity](https://arxiv.org/abs/cs/0410002). arXiv.
- <span id="hanel-2011"></span>**Hanel, Rudolf** and Stefan Thurner (2011). [A comprehensive classification of complex statistical systems and an axiomatic derivation of their entropy and distribution functions](https://doi.org/10.1209/0295-5075/93/20006). *Europhysics Letters* 93(2): 20006.
- <span id="hurlbert-1971"></span>**Hurlbert, Stuart H.** (1971). [The nonconcept of species diversity: a critique and alternative parameters](https://doi.org/10.2307/1934145). *Ecology* 52(4): 577–586.
- <span id="jaynes-1957"></span>**[Jaynes, E. T.](https://en.wikipedia.org/wiki/Edwin_Thompson_Jaynes)** (1957). Information theory and statistical mechanics. *Physical Review* [106(4): 620–630](https://doi.org/10.1103/PhysRev.106.620) and (II) [108(2): 171–190](https://doi.org/10.1103/PhysRev.108.171).
- <span id="jost-2006"></span>**Jost, Lou** (2006). [Entropy and diversity](https://doi.org/10.1111/j.2006.0030-1299.14714.x). *Oikos* 113(2): 363–375.
- <span id="kolmogorov-1958"></span>**[Kolmogorov, Andrey N.](/positioning/persons/k/kolmogorov/)** (1958). New metric invariant of transitive dynamical systems and endomorphisms of Lebesgue spaces. *Doklady Akademii Nauk SSSR* 119(5): 861–864.
- <span id="leinster-2021"></span>**Leinster, Tom** (2021). [*Entropy and Diversity: The Axiomatic Approach*](https://doi.org/10.1017/9781108963558). Cambridge: Cambridge University Press.
- <span id="nauenberg-2003"></span>**Nauenberg, Michael** (2003). [Critique of *q*-entropy for thermal statistics](https://doi.org/10.1103/PhysRevE.67.036114). *Physical Review E* 67: 036114.
- <span id="ornstein-1970"></span>**[Ornstein, Donald](https://en.wikipedia.org/wiki/Donald_Samuel_Ornstein)** (1970). [Bernoulli shifts with the same entropy are isomorphic](https://doi.org/10.1016/0001-8708%2870%2990029-0). *Advances in Mathematics* 4(3): 337–352.
- <span id="presse-2013"></span>**Pressé, Steve**, Kingshuk Ghosh, Julian Lee and Ken A. Dill (2013). [Nonadditive entropies yield probability distributions with biases not warranted by the data](https://doi.org/10.1103/PhysRevLett.111.180604). *Physical Review Letters* 111: 180604.
- <span id="schneider-1990"></span>**Schneider, Thomas D.** and R. Michael Stephens (1990). [Sequence logos: a new way to display consensus sequences](https://doi.org/10.1093/nar/18.20.6097). *Nucleic Acids Research* 18(20): 6097–6100.
- <span id="shannon-1948"></span>**[Shannon, Claude E.](/positioning/persons/s/shannon/)** (1948). [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal* 27(3): 379–423 (July) and [27(4): 623–656](https://doi.org/10.1002/j.1538-7305.1948.tb00917.x) (October).
- <span id="tribus-1971"></span>**[Tribus, Myron](https://en.wikipedia.org/wiki/Myron_Tribus)** and Edward C. McIrvine (1971). [Energy and information](https://doi.org/10.1038/scientificamerican0971-179). *Scientific American* 225(3): 179–188.
- <span id="tsallis-1988"></span>**Tsallis, Constantino** (1988). [Possible generalization of Boltzmann-Gibbs statistics](https://doi.org/10.1007/BF01016429). *Journal of Statistical Physics* 52(1–2): 479–487.
- <span id="vedral-2002"></span>**Vedral, Vlatko** (2002). [The role of relative entropy in quantum information theory](https://doi.org/10.1103/RevModPhys.74.197). *Reviews of Modern Physics* 74: 197–234.
- <span id="von-neumann-1927"></span>**[von Neumann, John](/positioning/persons/v/von-neumann/)** (1927). Thermodynamik quantenmechanischer Gesamtheiten. *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen* 1927: 273–291.
