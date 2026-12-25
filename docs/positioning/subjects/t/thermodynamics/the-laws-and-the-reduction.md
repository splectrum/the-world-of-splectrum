---
layout: default
lastmod: 2026-12-22
title: "The Laws and the Reduction"
description: "The four laws of thermodynamics, the statistical mechanics built to underwrite them, irreversibility and the H-theorem, and whether the reduction succeeds."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Thermodynamics](/positioning/subjects/t/thermodynamics/) > The laws and the reduction

# The Laws and the Reduction

## The four laws

**The zeroth law.** If two systems are each in thermal equilibrium with a third, they are in equilibrium with each other. It was numbered last — Ralph Fowler in the 1930s, after the first three had their numbers — once it was recognised that this transitivity is what makes temperature definable at all, and therefore logically prior to the laws that use the concept.

**The first law.** Energy is conserved; heat and work are two ways of transferring it. This is the law that makes energy accounting possible and rules out perpetual motion of the first kind.

**The second law.** The one that carries the field's weight and the one that causes its arguments. In Clausius's version heat does not pass spontaneously from a colder body to a hotter one; in Kelvin's, no cyclic process converts heat entirely into work. Entropy — [Clausius](#clausius-1865)'s coinage, 1865 — never decreases in an isolated system.

**The third law.** Absolute zero cannot be reached in a finite number of steps; entropy approaches a constant as temperature approaches zero.

That there are four laws is less settled than the numbering suggests. [Uffink](#uffink-2001)'s survey finds the Clausius, Kelvin, Planck, Carathéodory and Lieb–Yngvason formulations of the second law are **not straightforwardly equivalent to one another**, so "the second law" names a family whose members do different work.

## The statistical reading

[Boltzmann](/positioning/persons/b/boltzmann/) and [Gibbs](/positioning/persons/g/gibbs/) built the account intended to underwrite the laws from below. Boltzmann's entropy is the logarithm of the number of microscopic states compatible with a macroscopic description — entropy as a count. Gibbs's is defined over a probability distribution across microstates, and is the version that generalises.

The two are not interchangeable, and the difference became consequential when small systems did. They agree in the thermodynamic limit and diverge for systems of few particles. [Sheldon Goldstein](#goldstein-2020), [Joel Lebowitz](#goldstein-2020), [Roderich Tumulka](#goldstein-2020) and [Nino Zanghì](#goldstein-2020) argued in 2020 that they agree to leading order for macroscopic systems in equilibrium; Charlotte Werndl and Roman Frigg dispute that reconciliation. A separate exchange runs over which is correct for small systems: [Jörn Dunkel](#dunkel-2014) and [Stefan Hilbert](#dunkel-2014) argued in 2014 that the Gibbs volume entropy is the right one and that negative absolute temperatures are an artefact of using Boltzmann's; [Daan Frenkel](#frenkel-2015) and [Patrick Warren](#frenkel-2015) replied that the Gibbs entropy fails the zeroth-law requirement that bodies in equilibrium share a temperature, which Boltzmann's satisfies.

One technical fact drives much of what follows: **the Gibbs entropy is a constant of the motion.** Under the underlying dynamics it cannot increase — this is a theorem, not an interpretive position. The standard response is coarse-graining, but coarse-grained entropy increases only if the system is mixing, a condition Uffink describes as very demanding and which many real systems fail.

## Irreversibility, and what the H-theorem does not prove

[Uffink](#uffink-2001) (2001) keeps apart two things that are often run together: a law may fail to hold when time is reversed (*time-reversal non-invariance*), and a process may be impossible to undo (*irreversibility*).

Boltzmann's H-theorem appears to derive the approach to equilibrium from mechanics. Two objections from his own century established that it does not do so alone.

**[Loschmidt](#loschmidt-1876)'s reversibility objection** (1876): the underlying mechanics is time-symmetric, so for every trajectory in which entropy rises there is a reversed trajectory in which it falls. No time-asymmetric conclusion can follow from time-symmetric premises.

**[Zermelo](#zermelo-1896)'s recurrence objection** (1896), from Poincaré recurrence: a bounded mechanical system, rare starting states apart, returns arbitrarily close to any earlier state given enough time, so entropy cannot increase monotonically forever.

What the theorem actually uses is the *Stosszahlansatz*, the molecular chaos assumption — that the velocities of colliding particles are uncorrelated before collision but not after. That assumption is itself time-asymmetric, so the asymmetry is put in rather than derived. The modern reading is that the H-theorem establishes a statistical tendency, not a mechanical necessity, and Boltzmann himself came to call the second law a law of probability. Its direction he traced to an improbable beginning or, as a speculation, to our living in a region that by chance is not in equilibrium.

Where the asymmetry then comes from is open. **The past hypothesis** — that the universe began in an extremely low-entropy state, a thought of Boltzmann's that was named and developed by [David Albert](/positioning/persons/a/albert/) and Barry Loewer — is the best-known answer but is one position among several rather than a settled result. [John Earman](#earman-2006)'s "The 'Past Hypothesis': Not even false" (2006) argues it cannot be given a precise, coordinate-independent formulation in general relativity. [Huw Price](#price-1996) (1996) takes the low-entropy past as the thing to be explained: "the search for an explanation of temporal asymmetry leads to the question why the universe was in a very special condition early in its history"; [Craig Callender](#callender-2004) (2004) asks whether this initial condition is "itself in need of explanation" and answers: "I argue that it is not." Typicality approaches, dynamical-collapse approaches, and the perspectival reading described on [the entropy page](/positioning/subjects/t/thermodynamics/what-entropy-is/) are the other live options.

## Does thermodynamics reduce to statistical mechanics?

"Thermodynamics reduces to statistical mechanics" is a slogan covering at least three separable claims, and much of the dispute turns on which is meant:

1. Every thermodynamic quantity has a statistical-mechanical counterpart — temperature and mean kinetic energy, say.
2. The laws of thermodynamics are derivable from statistical mechanics, the second law in particular.
3. Thermodynamics retains no autonomous explanatory value once (1) and (2) are done.

One can hold (1) and deny (3), and several people do.

**On the reductionist side**, [Steven Weinberg](#weinberg-1992)'s *Dreams of a Final Theory* (1992) takes the strong line that higher-level science follows as a corollary once the fundamental level is settled. [Albert](#albert-2000)'s *Time and Chance* (2000), and the Mentaculus programme he developed with Loewer, treat statistical mechanics as foundational across the sciences.

The target of **[Craig Callender](#callender-2001)'s "Taking Thermodynamics Too Seriously"** (2001) is not statistical mechanics but the habit of treating thermodynamic laws as literal truths requiring reduction: he argues philosophers should give up part of the reduction project and deny that thermodynamics is "universally true and somehow independent of the statistics of the micro-constituents." The position is deflationary about thermodynamics rather than triumphant about reduction.

**On the anti-reduction side**, [Robert Batterman](#batterman-2002)'s *The Devil in the Details* (2002) argues that phase transitions resist reduction because their explanation runs through a singular limit: asymptotic explanation works by *deleting* information rather than supplying more of it, which is a different thing from micro-explanation. [John Norton](#norton-2012) answers directly that no actual infinity is required, leaving the reduction route open. The exchange is unresolved.

**A middle route runs through functionalism.** Katie Robertson proposes defining thermodynamic quantities by their nomological role and then asking what plays that role in statistical mechanics — if mean kinetic energy plays the temperature role, temperature functionally reduces to it. The claimed advantage is that functionalism specifies which mismatches between the two theories can be tolerated. Her ["Asymmetry, Abstraction, and Autonomy"](#robertson-2020) (2020) argues that coarse-grained dynamics can be genuinely autonomous rather than merely convenient. David Lavis, Reimer Kühn and Frigg argue that even a successful reduction would not exhaust what thermodynamics does.

[Frigg](#frigg-2008)'s "A Field Guide to Recent Work on the Foundations of Statistical Mechanics" (2008) is the standard survey.

## References

- <span id="albert-2000"></span>**[Albert, David Z.](/positioning/persons/a/albert/)** (2000). [*Time and Chance*](https://doi.org/10.4159/9780674020139). Cambridge, MA: Harvard University Press.
- <span id="batterman-2002"></span>**Batterman, Robert W.** (2002). [*The Devil in the Details*](https://doi.org/10.1093/0195146476.001.0001). Oxford: Oxford University Press.
- <span id="callender-2001"></span>**[Callender, Craig](https://en.wikipedia.org/wiki/Craig_Callender)** (2001). [Taking thermodynamics too seriously](https://doi.org/10.1016/S1355-2198%2801%2900025-9). *Studies in History and Philosophy of Modern Physics* 32(4): 539–553.
- <span id="callender-2004"></span>**[Callender, Craig](https://en.wikipedia.org/wiki/Craig_Callender)** (2004). [Measures, explanations and the past: should 'special' initial conditions be explained?](https://doi.org/10.1093/bjps/55.2.195) *British Journal for the Philosophy of Science* 55(2): 195–217. Quoted from the author's copy.
- <span id="clausius-1865"></span>**[Clausius, Rudolf](https://en.wikipedia.org/wiki/Rudolf_Clausius)** (1865). [Ueber verschiedene für die Anwendung bequeme Formen der Hauptgleichungen der mechanischen Wärmetheorie](https://doi.org/10.1002/andp.18652010702). *Annalen der Physik* 201(7): 353–400.
- <span id="dunkel-2014"></span>**[Dunkel, Jörn](https://en.wikipedia.org/wiki/J%C3%B6rn_Dunkel)** and Stefan Hilbert (2014). [Consistent thermostatistics forbids negative absolute temperatures](https://doi.org/10.1038/nphys2815). *Nature Physics* 10(1): 67–72.
- <span id="earman-2006"></span>**[Earman, John](https://en.wikipedia.org/wiki/John_Earman)** (2006). [The "past hypothesis": not even false](https://doi.org/10.1016/j.shpsb.2006.03.002). *Studies in History and Philosophy of Modern Physics* 37(3): 399–430.
- <span id="frenkel-2015"></span>**[Frenkel, Daan](https://en.wikipedia.org/wiki/Daan_Frenkel)** and Patrick B. Warren (2015). [Gibbs, Boltzmann, and negative temperatures](https://doi.org/10.1119/1.4895828). *American Journal of Physics* 83(2): 163–170.
- <span id="frigg-2008"></span>**[Frigg, Roman](https://en.wikipedia.org/wiki/Roman_Frigg)** (2008). [A field guide to recent work on the foundations of statistical mechanics](https://arxiv.org/abs/0804.0399). In Dean Rickles (ed.), *The Ashgate Companion to Contemporary Philosophy of Physics*, 99–196. London: Ashgate.
- <span id="goldstein-2020"></span>**[Goldstein, Sheldon](https://en.wikipedia.org/wiki/Sheldon_Goldstein)**, [Joel L. Lebowitz](https://en.wikipedia.org/wiki/Joel_Lebowitz), Roderich Tumulka and Nino Zanghì (2020). [Gibbs and Boltzmann entropy in classical and quantum mechanics](https://doi.org/10.1142/9789811211720_0014). In *Statistical Mechanics and Scientific Explanation*, 519–581. World Scientific. [arXiv:1903.11870](https://arxiv.org/abs/1903.11870).
- <span id="loschmidt-1876"></span>**[Loschmidt, Josef](/positioning/persons/l/loschmidt/)** (1876). Über den Zustand des Wärmegleichgewichtes eines Systems von Körpern mit Rücksicht auf die Schwerkraft. *Sitzungsberichte der Kaiserlichen Akademie der Wissenschaften in Wien, Mathematisch-Naturwissenschaftliche Classe* 73(2): 128–142.
- <span id="norton-2012"></span>**[Norton, John D.](https://en.wikipedia.org/wiki/John_D._Norton)** (2012). [Approximation and idealization: why the difference matters](https://doi.org/10.1086/664746). *Philosophy of Science* 79(2): 207–232.
- <span id="price-1996"></span>**[Price, Huw](/positioning/persons/p/price-h/)** (1996). [*Time's Arrow and Archimedes' Point: New Directions for the Physics of Time*](https://doi.org/10.1093/acprof:oso/9780195117981.001.0001). New York: Oxford University Press. Chapter 1 quoted from the [author's copy](https://prce.hu/w/TAAPch1.html).
- <span id="robertson-2020"></span>**Robertson, Katie** (2020). [Asymmetry, abstraction, and autonomy: justifying coarse-graining in statistical mechanics](https://doi.org/10.1093/bjps/axy020). *British Journal for the Philosophy of Science* 71(2): 547–579.
- <span id="uffink-2001"></span>**Uffink, Jos** (2001). [Bluff your way in the second law of thermodynamics](https://doi.org/10.1016/S1355-2198%2801%2900016-8). *Studies in History and Philosophy of Modern Physics* 32(3): 305–394. Open copy: [arXiv](https://arxiv.org/abs/cond-mat/0005327).
- <span id="weinberg-1992"></span>**[Weinberg, Steven](https://en.wikipedia.org/wiki/Steven_Weinberg)** (1992). *Dreams of a Final Theory*.
- <span id="zermelo-1896"></span>**[Zermelo, Ernst](/positioning/persons/z/zermelo/)** (1896). [Ueber einen Satz der Dynamik und die mechanische Wärmetheorie](https://doi.org/10.1002/andp.18962930314). *Annalen der Physik* 57(3): 485–494.

---

See also: [Thermodynamics](/positioning/subjects/t/thermodynamics/) · [Emergence](/positioning/subjects/e/emergence/) · [Phase transitions](/positioning/subjects/p/phase-transitions/)
