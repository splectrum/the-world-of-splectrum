---
layout: default
lastmod: 2026-12-31
title: "Entropy"
description: "Entropy in physics, information theory, ecology and economics: what it measures, whether it is disorder, and whether its uses are one idea."
index_name: "Entropy"
field: "physics, information theory, mathematics"
summary: "Entropy is, in physics, what grows when energy loses its power to do work. In information theory it is the average of what one does not know before a message comes. Whether these are one idea is disputed."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Entropy

# Entropy

{% include subject-summary.html %}

Milk poured into coffee spreads, and never gathers again. A hot cup cools, and the room does not give the heat back. *Entropy* is the quantity that grows in such cases. In physics it tells how far energy has lost its power to do work, and, counted from the smallest parts, in how many ways a state can come about.

The word was coined for heat in 1865. In 1948 [Claude Shannon](/positioning/persons/s/shannon/) gave it to a measure of how much one does not know before a message arrives. Today it is used in mathematics, ecology and economics as well. Most of these uses share a formula. Whether they also share an idea is disputed.

---

## Heat

**Clausius entropy.** Heat can drive an engine only when it passes from something hot to something cold, as [Sadi Carnot](https://en.wikipedia.org/wiki/Nicolas_L%C3%A9onard_Sadi_Carnot) had seen. If it flows across with no engine between, the chance is lost. [Rudolf Clausius](#clausius-1865) (1865) found a quantity that keeps account of this loss. It changes by the heat that goes into a body, divided by the temperature at which it goes in. So the same heat raises the entropy of something cold by more than it lowers that of something hot. He named it after the Greek *tropē*, a transformation, and as like the word *energy* as he could make it.

**The second law.** The entropy of a system on its own never falls. The laws by which single molecules move would allow the film to run backwards, but this one tells earlier from later. That there is an *arrow of time* at all is therefore often traced to a world that began with very low entropy; this is told under [thermodynamics](/positioning/subjects/t/thermodynamics/the-laws-and-the-reduction/).

---

## Counting the ways

**Boltzmann entropy.** Why does the milk spread? No law drives its drops apart. But there are far more ways for it to be spread than to stay together, and so it is almost certain to be found spread. For [Ludwig Boltzmann](/positioning/persons/b/boltzmann/) the entropy of a state as we observe it grows with the number *W* of arrangements of the smallest parts by which it can come about: *S = k* log *W*, as [Max Planck](/positioning/persons/p/planck/) later wrote it. A fall of entropy is then not impossible, only extremely improbable.

**Gibbs entropy.** Not all arrangements need be equally probable. [J. Willard Gibbs](/positioning/persons/g/gibbs/) took the average over their probabilities, −*k* Σ *p* log *p*, and if all are equal this comes to the same as Boltzmann's formula. Which of the two comes first, and whether entropy belongs to the thing or to our knowledge of it, is told under [entropy in thermodynamics](/positioning/subjects/t/thermodynamics/what-entropy-is/).

**Von Neumann entropy** does the same for quantum states ([1927](#von-neumann-1927)). It has a consequence that is strange if entropy measures what is unknown. Of two *entangled* particles one can know the joint state completely, with entropy zero, and still each by itself has entropy. This then measures how closely they are entangled ([Vlatko Vedral](#vedral-2002), 2002).

**Black hole entropy.** What falls into a black hole takes its entropy with it, and this would be lost to the world if the black hole had none. [Jacob Bekenstein](#bekenstein-2008) concluded that it has, and that it grows with the area of its surface. Whether this is the same quantity is told under [black hole thermodynamics](/positioning/subjects/t/thermodynamics/black-holes/).

---

## Is entropy disorder?

**Entropy as disorder.** Entropy is often explained as a measure of disorder. The gloss goes back to [Hermann von Helmholtz](https://en.wikipedia.org/wiki/Hermann_von_Helmholtz), who used it in 1882 of the motion in a gas, and there it fits ([Dan Styer](#styer-2019), 2019).

**Where it misleads.** Oil and vinegar that have been shaken part again, the oil above and the vinegar below. It looks more orderly, and yet the entropy has grown. Hard balls that are packed closely enough form a crystal, since each then has more room to move around its place. Here order comes from entropy ([Daan Frenkel](#frenkel-2015b), 2015). Styer therefore speaks of the number of ways, and others of how widely energy is spread. As a first picture disorder can still be of use in teaching, holds [Jesper Haglund](#haglund-2017) (2017).

**Life** builds up order and seems to go against the law. But it lets out more entropy into its surroundings than it loses itself. More is told under [life and energy](/positioning/subjects/l/life/life-and-energy/).

---

## Messages

**Shannon entropy.** How much do I learn when I am told how a coin fell? If it was fair, one *bit*. If it always falls heads, nothing. The entropy of a source, H = −Σ *p* log *p*, is the average of what each of its signs tells, or of what one does not know before it comes ([1948](#shannon-1948)). It also says how far messages can be shortened without loss. What they mean does not enter. The formula has the form of Gibbs's, and from there Shannon took the name.

**Relative entropy.** If one takes a fair coin for one that falls heads nine times in ten, and writes down its throws in a code made for this, one needs about 0.74 bits too many for each throw. This extra is the *relative entropy* of the two ([Solomon Kullback and Richard Leibler](#kullback-1951), 1951). It measures how wrong an assumption is.

**Mutual information** is what one thing tells about another: how much of my uncertainty about the one goes when I learn the other. Two copies of one throw share a bit, and two separate throws share nothing.

**Kolmogorov complexity** looks at a single text and not at a source. A thousand noughts can be described in a few words, a thousand throws of a coin mostly only by writing them out. The length of the shortest description is the *complexity* of the text, after [Andrey Kolmogorov](/positioning/persons/k/kolmogorov/). For a source that itself has a short description the average agrees with Shannon's measure ([Peter Grünwald and Paul Vitányi](#grunwald-2004), 2004).

---

## Reasoning and forecasting

If entropy measures what is not known, it can be used to reason about what one does not know.

**The maximum entropy principle.** Of a die I know only that its average is not 3.5 but 4.5. Which chances should I give to the six sides? Those that fit what I know and assume nothing more, and these are the ones with the largest entropy. This is the principle of [Edwin Jaynes](#jaynes-1957) (1957), and by it he derived the formulas of Gibbs. For Jaynes the entropy of a gas is then about what we know of it, and this is disputed; see [entropy in thermodynamics](/positioning/subjects/t/thermodynamics/what-entropy-is/#the-epistemic-reading).

**Kolmogorov–Sinai entropy** measures how much each new observation of a moving system adds to what the earlier ones told ([Kolmogorov](#kolmogorov-1958), 1958; [Yakov Sinai](#sinai-1959), 1959). A clock adds nothing. Take a number between 0 and 1, double it, drop what stands before the point, and go on. Each step brings to light one more binary digit of the first number, one bit a step. The rule is strict, and still the course cannot be foretold for long. Such systems are called *chaotic*.

**Topological entropy** leaves chance out. It asks only how fast the number of different courses grows that such a system can take ([Adler and others](#adler-1965), 1965).

---

## Ecology and economics

**Diversity.** A forest in which ten kinds of tree are equally common is more diverse than one in which nine of them are rare. What kind will the next tree be? The harder this is to guess, the more diverse the forest, and so entropy is used as a measure (the *Shannon index*). But the number is easily misread. If nine in ten of a million equally common species die out, the index falls by only about 17 per cent ([Tom Leinster](#leinster-2021), 2021, after [Lou Jost](#jost-2007), 2007). Jost ([2006](#jost-2006)) therefore argues for turning it into an *effective number of species*, and this falls by 90 per cent.

**The Theil index** measures inequality ([Henri Theil](#theil-1967), 1967). It compares each group's share of the income with its share of the people. It is the relative entropy of the two, zero when they agree, and it can be divided into inequality between groups and within them.

**Economics and the second law.** Here it is not the formula that is borrowed but the law. An economy takes in what is low in entropy and gives out waste, argued [Nicholas Georgescu-Roegen](#georgescu-roegen-1971) (1971), and so it cannot grow without end. Since energy comes in from the sun, all materials could be recycled, replies [Robert Ayres](#ayres-1999) (1999). The price is that at every moment a large stock of waste lies waiting for its turn.

---

## One idea or several?

**The same concept.** That one formula turns up in two fields proves nothing, wrote [Jaynes](#jaynes-1957) (1957). One has to find a point of view from which the two are the same concept, and he believed that he had: both measure what is not known.

**Only the same form.** Information and entropy "while having the same form, are conceptually different", answers [Owen Maroney](#maroney-2005) (2005). [Jeffrey Wicken](#wicken-1987) (1987) would even take the word back from information theory, so that nobody applies the second law where it does not belong. [Roman Frigg and Charlotte Werndl](#frigg-2011) (2011) find that most of the notions can be understood as kinds of information, but not those of Clausius and of topology.

**A link through heat.** The two meet in *Maxwell's demon*, a being that sorts molecules by what it knows of them and so lowers entropy without work. That it must fail has been explained by the cost of information: to erase one bit gives off at least a certain amount of heat (*Landauer's principle*). The argument, and what is doubted about it, is told under [the thermodynamics of information](/positioning/subjects/t/thermodynamics/information-and-computation/).

**The Shannon–Khinchin axioms.** What should one expect of any measure of uncertainty? Shannon asked this, and the usual list of answers has four parts, after him and Aleksandr Khinchin. Small changes in the probabilities should change it little. It should be largest when all cases are equally probable. A case that never happens should add nothing. And the uncertainty about two things should be that about the first, plus what is left of the second once the first is known. Only one formula fits all four, apart from the choice of a unit.

**Other entropies.** Whoever drops the fourth demand gets others ([Rudolf Hanel and Stefan Thurner](#hanel-2011), 2011). [Constantino Tsallis](#tsallis-1988) (1988) proposed the best known. A thermometer works because two bodies in contact come to a common temperature. With this entropy that no longer holds, objects [Michael Nauenberg](#nauenberg-2003) (2003). It is meant for systems in which even distant parts hang together, replies [Tsallis](#tsallis-2004) (2004), and there it is the usual entropy that fails to grow in step with size.

---

## References

- <span id="adler-1965"></span>**Adler, R. L.**, A. G. Konheim and M. H. McAndrew (1965). [Topological entropy](https://doi.org/10.1090/S0002-9947-1965-0175106-9). *Transactions of the American Mathematical Society* 114(2): 309–319.
- <span id="ayres-1999"></span>**Ayres, Robert U.** (1999). [The second law, the fourth law, recycling and limits to growth](https://doi.org/10.1016/S0921-8009(98)00098-6). *Ecological Economics* 29(3): 473–483.
- <span id="bekenstein-2008"></span>**Bekenstein, Jacob D.** (2008). [Bekenstein-Hawking entropy](https://doi.org/10.4249/scholarpedia.7375). *Scholarpedia* 3(10): 7375.
- <span id="clausius-1865"></span>**[Clausius, Rudolf](https://en.wikipedia.org/wiki/Rudolf_Clausius)** (1865). [Ueber verschiedene für die Anwendung bequeme Formen der Hauptgleichungen der mechanischen Wärmetheorie](https://doi.org/10.1002/andp.18652010702). *Annalen der Physik* 201(7): 353–400.
- <span id="frenkel-2015b"></span>**[Frenkel, Daan](https://en.wikipedia.org/wiki/Daan_Frenkel)** (2015). [Order through entropy](https://doi.org/10.1038/nmat4178). *Nature Materials* 14(1): 9–12.
- <span id="frigg-2011"></span>**[Frigg, Roman](https://en.wikipedia.org/wiki/Roman_Frigg)** and [Charlotte Werndl](https://en.wikipedia.org/wiki/Charlotte_Werndl) (2011). [Entropy: a guide for the perplexed](https://doi.org/10.1093/acprof:oso/9780199577439.003.0005). In Claus Beisbart and Stephan Hartmann (eds), *Probabilities in Physics*, 115–142. Oxford: Oxford University Press.
- <span id="georgescu-roegen-1971"></span>**[Georgescu-Roegen, Nicholas](https://en.wikipedia.org/wiki/Nicholas_Georgescu-Roegen)** (1971). [*The Entropy Law and the Economic Process*](https://doi.org/10.4159/harvard.9780674281653). Cambridge, MA: Harvard University Press.
- <span id="grunwald-2004"></span>**Grünwald, Peter** and Paul Vitányi (2004). [Shannon information and Kolmogorov complexity](https://arxiv.org/abs/cs/0410002). arXiv.
- <span id="haglund-2017"></span>**Haglund, Jesper** (2017). [Good use of a "bad" metaphor: entropy as disorder](https://doi.org/10.1007/s11191-017-9892-4). *Science & Education* 26(3–4): 205–214.
- <span id="hanel-2011"></span>**Hanel, Rudolf** and Stefan Thurner (2011). [A comprehensive classification of complex statistical systems and an axiomatic derivation of their entropy and distribution functions](https://doi.org/10.1209/0295-5075/93/20006). *Europhysics Letters* 93(2): 20006.
- <span id="jaynes-1957"></span>**[Jaynes, E. T.](https://en.wikipedia.org/wiki/Edwin_Thompson_Jaynes)** (1957). Information theory and statistical mechanics. *Physical Review* [106(4): 620–630](https://doi.org/10.1103/PhysRev.106.620) and (II) [108(2): 171–190](https://doi.org/10.1103/PhysRev.108.171).
- <span id="jost-2006"></span>**Jost, Lou** (2006). [Entropy and diversity](https://doi.org/10.1111/j.2006.0030-1299.14714.x). *Oikos* 113(2): 363–375.
- <span id="jost-2007"></span>**Jost, Lou** (2007). [Partitioning diversity into independent alpha and beta components](https://doi.org/10.1890/06-1736.1). *Ecology* 88(10): 2427–2439.
- <span id="kolmogorov-1958"></span>**[Kolmogorov, Andrey N.](/positioning/persons/k/kolmogorov/)** (1958). New metric invariant of transitive dynamical systems and endomorphisms of Lebesgue spaces. *Doklady Akademii Nauk SSSR* 119(5): 861–864.
- <span id="kullback-1951"></span>**[Kullback, Solomon](https://en.wikipedia.org/wiki/Solomon_Kullback)** and [Richard Leibler](https://en.wikipedia.org/wiki/Richard_Leibler) (1951). [On information and sufficiency](https://doi.org/10.1214/aoms/1177729694). *The Annals of Mathematical Statistics* 22(1): 79–86.
- <span id="leinster-2021"></span>**Leinster, Tom** (2021). [*Entropy and Diversity: The Axiomatic Approach*](https://doi.org/10.1017/9781108963558). Cambridge: Cambridge University Press.
- <span id="maroney-2005"></span>**Maroney, O. J. E.** (2005). [The (absence of a) relationship between thermodynamic and logical reversibility](https://doi.org/10.1016/j.shpsb.2004.11.006). *Studies in History and Philosophy of Modern Physics* 36(2): 355–374. [arXiv:physics/0406137](https://arxiv.org/abs/physics/0406137).
- <span id="nauenberg-2003"></span>**Nauenberg, Michael** (2003). [Critique of *q*-entropy for thermal statistics](https://doi.org/10.1103/PhysRevE.67.036114). *Physical Review E* 67: 036114.
- <span id="shannon-1948"></span>**[Shannon, Claude E.](/positioning/persons/s/shannon/)** (1948). [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal* 27(3): 379–423 (July) and [27(4): 623–656](https://doi.org/10.1002/j.1538-7305.1948.tb00917.x) (October).
- <span id="sinai-1959"></span>**[Sinai, Yakov G.](https://en.wikipedia.org/wiki/Yakov_Sinai)** (1959). On the notion of entropy of a dynamical system. *Doklady Akademii Nauk SSSR* 124: 768–771.
- <span id="styer-2019"></span>**Styer, Dan** (2019). [Entropy as disorder: history of a misconception](https://doi.org/10.1119/1.5126822). *The Physics Teacher* 57(7): 454–458. [Author's copy](https://isis2.cc.oberlin.edu/physics/dstyer/entropy/EntropyAsDisorder.pdf).
- <span id="theil-1967"></span>**[Theil, Henri](https://en.wikipedia.org/wiki/Henri_Theil)** (1967). *Economics and Information Theory*. Amsterdam: North-Holland.
- <span id="tsallis-1988"></span>**Tsallis, Constantino** (1988). [Possible generalization of Boltzmann-Gibbs statistics](https://doi.org/10.1007/BF01016429). *Journal of Statistical Physics* 52(1–2): 479–487.
- <span id="tsallis-2004"></span>**[Tsallis, Constantino](https://en.wikipedia.org/wiki/Constantino_Tsallis)** (2004). [Comment on "Critique of *q*-entropy for thermal statistics"](https://doi.org/10.1103/PhysRevE.69.038101). *Physical Review E* 69: 038101.
- <span id="vedral-2002"></span>**Vedral, Vlatko** (2002). [The role of relative entropy in quantum information theory](https://doi.org/10.1103/RevModPhys.74.197). *Reviews of Modern Physics* 74: 197–234.
- <span id="von-neumann-1927"></span>**[von Neumann, John](/positioning/persons/v/von-neumann/)** (1927). Thermodynamik quantenmechanischer Gesamtheiten. *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen* 1927: 273–291.
- <span id="wicken-1987"></span>**Wicken, Jeffrey S.** (1987). [Entropy and information: suggestions for common language](https://doi.org/10.1086/289369). *Philosophy of Science* 54(2): 176–193.
