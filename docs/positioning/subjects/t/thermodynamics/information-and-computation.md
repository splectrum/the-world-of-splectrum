---
layout: default
lastmod: 2026-12-31
title: "Thermodynamics of Information and Computation"
description: "Maxwell's demon, Szilárd's engine and Landauer's principle: what it costs to erase a bit, whether this saves the second law, and computing."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Thermodynamics](/positioning/subjects/t/thermodynamics/) > Thermodynamics of Information and Computation

# Thermodynamics of Information and Computation

Could someone who sees every single molecule break the second law? [James Clerk Maxwell](/positioning/persons/m/maxwell/) asked this in a letter of 1867. The most common answer is that knowing is not free: whoever handles information must in the end give off heat. This would make information something physical. Whether the answer proves so much is disputed.

---

## The demon

**Maxwell's demon.** A box of gas is divided by a wall with a small door. A being watches the molecules. It lets the fast ones through to the right and the slow ones to the left. Soon one side is hot and the other cold, though no work was done, and an engine could run on the difference. Maxwell wanted to show that the second law holds only for very many molecules together, and only very probably ([1867](#maxwell-1867)). The name *demon* came from [William Thomson](#thomson-1874), later Lord Kelvin (1874).

**The trapdoor.** Must it be a being? A light door on a spring might open to one side only, and sort the molecules by itself. But so light a door would soon be shaken by the same molecules, showed [Marian Smoluchowski](#smoluchowski-1912) (1912). It would open and shut at random, and let as many back as through. Perhaps a thinking being could do what a mere device cannot.

**Szilárd's engine.** A box holds a single molecule. Put in a wall, look which side the molecule is on, and let it push the wall away. In this way one gets work from heat, and it is the looking that makes it possible. To gain this knowledge must therefore cost at least as much entropy, argued [Leó Szilárd](#szilard-1929) (1929). For what he had found there was as yet no name. It was one *bit*, one answer to a question of yes or no.

**Shannon's measure.** [Claude Shannon](/positioning/persons/s/shannon/) gave a general measure of information in 1948, counted in bits, and its formula was the one that [Gibbs](/positioning/persons/g/gibbs/) had used for entropy. [John von Neumann](/positioning/persons/v/von-neumann/) is said to have advised the name: nobody knows what entropy really is, so in a debate one will always have the advantage ([Tribus and McIrvine](#tribus-1971), 1971). Shannon did not believe the story when he was asked in [1982](#shannon-1982). Whether the two are one thing is told under [entropy](/positioning/subjects/e/entropy/#one-idea-or-several).

---

## What does it cost to handle information?

**The cost of measuring.** To see a molecule one must shine light on it, argued [Léon Brillouin](#brillouin-1951) (1951), and that light costs more than the demon gains. But one need not use light. There are ways of measuring that cost as little as one likes, answered [Bennett](/positioning/persons/b/bennett/) later ([1982](#bennett-1982)).

**Landauer's principle.** What costs, held [Rolf Landauer](/positioning/persons/l/landauer/) ([1961](#landauer-1961)), is to *forget*. Set a switch to zero, wherever it stood before. Two different states have become one, and one cannot tell any more which it was. In such a step at least a certain small amount of heat must be given off. It depends only on the temperature (*kT* ln 2 for each bit). Steps that can be traced back need cost nothing.

**The demon's memory.** The demon has to remember what it saw. Its memory fills up, and to go on it must be wiped clean. This costs at least what the demon has won, argued [Charles Bennett](#bennett-1982) (1982). [Oliver Penrose](#penrose-1970) had come to much the same answer in 1970 ([Maroney](#maroney-2009b), 2009). It is the one that most textbooks give today.

**The experiments.** A tiny bead in water was held by light in one of two hollows, and stood for a bit. To push it into the left hollow, wherever it had been, gave off heat. The slower it was done the less heat there was, down to Landauer's limit and not below ([Antoine Bérut and others](#berut-2012), 2012). Later the principle was tested with tiny magnets ([Jeongmin Hong and others](#hong-2016), 2016) and with a cloud of very cold atoms ([Stefan Aimet and others](#aimet-2025), 2025).

---

## Does this save the second law?

**The circularity objection.** Why does erasing cost heat? Because of the second law, says the usual proof. Then one cannot in turn save the second law by the cost of erasing, object [John Earman and John Norton](#earman-1998) (1998, [1999](#earman-1999)). And if one leaves the law out, the principle has no proof. A bit is so small, adds [Norton](#norton-2011) (2011), that the trembling of the molecules is as large as the effect. No step on this scale can be made without loss, he argues, whether or not anything is erased.

**A consequence of the law.** Landauer's principle is in a sense a restatement of the second law, granted [Bennett](#bennett-2003) (2003). It is still worth having, since it tells where the cost lies. People had believed that every act of measuring or reckoning must cost something, and this was wrong.

**Logical and thermodynamic reversibility.** To erase a bit gives off heat. But the surroundings gain by this just the entropy that the memory loses, and so the step as a whole can be run without loss, argues [Owen Maroney](#maroney-2005) (2005). That a step cannot be traced back in logic does not make it one that cannot be undone in physics. Information is for him one thing and entropy another, and the demon can be dealt with without speaking of information.

**The law as a premise.** One may simply take the second law for granted and ask what it says of computers, hold [James Ladyman and others](#ladyman-2007) (2007). Then the principle follows for every device that carries out the same logical step ([Ladyman and Katie Robertson](#ladyman-2013), 2013).

**Measurement and feedback.** One can also widen the law, and enter in the books what the demon knows. It can then gain work, but at most as much as its knowledge allows. [Takahiro Sagawa and Masahito Ueda](#sagawa-2010) (2010) gave the formula for this, and [Sosuke Ito](/positioning/persons/i/ito/) carried it on.

---

## What must a computer give off?

**Reversible computing.** Computers get hot. Must they? A computer that never throws anything away could in principle be run as gently as one likes, without loss, showed [Bennett](#bennett-1973) (1973). It would have to keep all that it worked out on the way, and then undo it step by step. Such a machine would be very slow. The computers of today give off far more than Landauer's limit in any case.

**The stochastic thermodynamics of computation.** A real computer has to be finished in time, and is never near equilibrium. Two circuits that work out the same thing can differ in how much heat they must give off, since the parts of the one are linked in another way than those of the other. How the cost depends on the way in which one computes is studied with the tools of [non-equilibrium thermodynamics](/positioning/subjects/t/thermodynamics/away-from-equilibrium/) ([David Wolpert](#wolpert-2019), 2019).

---

## References

- <span id="aimet-2025"></span>**Aimet, Stefan**, and others (2025). [Experimentally probing Landauer's principle in the quantum many-body regime](https://doi.org/10.1038/s41567-025-02930-9). *Nature Physics* 21(8): 1326–1331. [arXiv:2407.21690](https://arxiv.org/abs/2407.21690).
- <span id="bennett-1973"></span>**[Bennett, Charles H.](/positioning/persons/b/bennett/)** (1973). [Logical reversibility of computation](https://doi.org/10.1147/rd.176.0525). *IBM Journal of Research and Development* 17(6): 525–532.
- <span id="bennett-1982"></span>**[Bennett, Charles H.](/positioning/persons/b/bennett/)** (1982). [The thermodynamics of computation — a review](https://doi.org/10.1007/BF02084158). *International Journal of Theoretical Physics* 21(12): 905–940.
- <span id="bennett-2003"></span>**[Bennett, Charles H.](/positioning/persons/b/bennett/)** (2003). [Notes on Landauer's principle, reversible computation, and Maxwell's Demon](https://doi.org/10.1016/S1355-2198%2803%2900039-X). *Studies in History and Philosophy of Modern Physics* 34(3): 501–510.
- <span id="brillouin-1951"></span>**[Brillouin, Léon](https://en.wikipedia.org/wiki/L%C3%A9on_Brillouin)** (1951). [Maxwell's demon cannot operate: information and entropy. I](https://doi.org/10.1063/1.1699951). *Journal of Applied Physics* 22(3): 334–337.
- <span id="berut-2012"></span>**Bérut, Antoine**, Artak Arakelyan, Artyom Petrosyan, Sergio Ciliberto, Raoul Dillenschneider and Eric Lutz (2012). [Experimental verification of Landauer's principle linking information and thermodynamics](https://doi.org/10.1038/nature10872). *Nature* 483(7388): 187–189.
- <span id="earman-1998"></span>**[Earman, John](https://en.wikipedia.org/wiki/John_Earman)** and [John D. Norton](https://en.wikipedia.org/wiki/John_D._Norton) (1998). [Exorcist XIV: the wrath of Maxwell's demon. Part I. From Maxwell to Szilard](https://doi.org/10.1016/S1355-2198%2898%2900023-9). *Studies in History and Philosophy of Modern Physics* 29(4): 435–471.
- <span id="earman-1999"></span>**[Earman, John](https://en.wikipedia.org/wiki/John_Earman)** and [John D. Norton](https://en.wikipedia.org/wiki/John_D._Norton) (1999). [Exorcist XIV: the wrath of Maxwell's demon. Part II. From Szilard to Landauer and beyond](https://doi.org/10.1016/S1355-2198%2898%2900026-4). *Studies in History and Philosophy of Modern Physics* 30(1): 1–40.
- <span id="hong-2016"></span>**Hong, Jeongmin**, Brian Lambson, Scott Dhuey and Jeffrey Bokor (2016). [Experimental test of Landauer's principle in single-bit operations on nanomagnetic memory bits](https://doi.org/10.1126/sciadv.1501492). *Science Advances* 2(3): e1501492.
- <span id="ladyman-2007"></span>**[Ladyman, James](https://en.wikipedia.org/wiki/James_Ladyman)**, Stuart Presnell, Anthony J. Short and Berry Groisman (2007). [The connection between logical and thermodynamic irreversibility](https://doi.org/10.1016/j.shpsb.2006.03.007). *Studies in History and Philosophy of Modern Physics* 38(1): 58–79.
- <span id="ladyman-2013"></span>**[Ladyman, James](https://en.wikipedia.org/wiki/James_Ladyman)** and Katie Robertson (2013). [Landauer defended: reply to Norton](https://doi.org/10.1016/j.shpsb.2013.02.005). *Studies in History and Philosophy of Modern Physics* 44(3): 263–271.
- <span id="landauer-1961"></span>**[Landauer, Rolf](/positioning/persons/l/landauer/)** (1961). [Irreversibility and heat generation in the computing process](https://doi.org/10.1147/rd.53.0183). *IBM Journal of Research and Development* 5(3): 183–191.
- <span id="maroney-2005"></span>**Maroney, O. J. E.** (2005). [The (absence of a) relationship between thermodynamic and logical reversibility](https://doi.org/10.1016/j.shpsb.2004.11.006). *Studies in History and Philosophy of Modern Physics* 36(2): 355–374. [arXiv:physics/0406137](https://arxiv.org/abs/physics/0406137).
- <span id="maroney-2009b"></span>**Maroney, Owen** (2009). [Information processing and thermodynamic entropy](https://plato.stanford.edu/entries/information-entropy/). *Stanford Encyclopedia of Philosophy*.
- <span id="maxwell-1867"></span>**[Maxwell, James Clerk](/positioning/persons/m/maxwell/)**. Letter to [Peter Guthrie Tait](https://en.wikipedia.org/wiki/Peter_Guthrie_Tait), 11 December 1867. In Cargill Gilston Knott, [*Life and Scientific Work of Peter Guthrie Tait*](https://archive.org/details/lifescientificwo00knotuoft), 213–214. Cambridge: Cambridge University Press, 1911.
- <span id="norton-2011"></span>**[Norton, John D.](https://en.wikipedia.org/wiki/John_D._Norton)** (2011). [Waiting for Landauer](https://doi.org/10.1016/j.shpsb.2011.05.002). *Studies in History and Philosophy of Modern Physics* 42(3): 184–198.
- <span id="penrose-1970"></span>**[Penrose, Oliver](https://en.wikipedia.org/wiki/Oliver_Penrose)** (1970). *Foundations of Statistical Mechanics: A Deductive Treatment*. Oxford: Pergamon.
- <span id="sagawa-2010"></span>**Sagawa, Takahiro**, and Masahito Ueda (2010). [Generalized Jarzynski equality under nonequilibrium feedback control](https://doi.org/10.1103/PhysRevLett.104.090602). *Physical Review Letters* 104(9): 090602. [arXiv:0907.4914](https://arxiv.org/abs/0907.4914).
- <span id="shannon-1982"></span>**[Shannon, Claude E.](/positioning/persons/s/shannon/)** (1982). [Oral history](https://ethw.org/Oral-History:Claude_E._Shannon). Interview by Robert Price, 28 July 1982. IEEE History Center.
- <span id="smoluchowski-1912"></span>**[Smoluchowski, Marian](https://en.wikipedia.org/wiki/Marian_Smoluchowski)** (1912). Experimentell nachweisbare, der üblichen Thermodynamik widersprechende Molekularphänomene. *Physikalische Zeitschrift* 13: 1069–1080.
- <span id="szilard-1929"></span>**[Szilard, Leo](https://en.wikipedia.org/wiki/Leo_Szilard)** (1929). [Über die Entropieverminderung in einem thermodynamischen System bei Eingriffen intelligenter Wesen](https://doi.org/10.1007/BF01341281). *Zeitschrift für Physik* 53(11–12): 840–856.
- <span id="thomson-1874"></span>**[Thomson, William](https://en.wikipedia.org/wiki/Lord_Kelvin)** (1874). [Kinetic theory of the dissipation of energy](https://doi.org/10.1038/009441c0). *Nature* 9(232): 441–444.
- <span id="tribus-1971"></span>**[Tribus, Myron](https://en.wikipedia.org/wiki/Myron_Tribus)** and Edward C. McIrvine (1971). [Energy and information](https://doi.org/10.1038/scientificamerican0971-179). *Scientific American* 225(3): 179–188.
- <span id="wolpert-2019"></span>**[Wolpert, David H.](/positioning/persons/w/wolpert/)** (2019). [The stochastic thermodynamics of computation](https://doi.org/10.1088/1751-8121/ab0850). *Journal of Physics A: Mathematical and Theoretical* 52(19): 193001.
