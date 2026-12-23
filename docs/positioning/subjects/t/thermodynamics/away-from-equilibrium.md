---
layout: default
lastmod: 2026-09-14
title: "Away from Equilibrium"
description: "Non-equilibrium thermodynamics: Onsager's relations near equilibrium, the rival frameworks, Prigogine's dissipative structures, stochastic thermodynamics."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Thermodynamics](/positioning/subjects/t/thermodynamics/) > Away from equilibrium

# Away from Equilibrium

Classical thermodynamics is a theory of equilibrium — of states systems settle into and transitions between them. Most of the world is not in equilibrium. Living things, weather, flames, economies and the universe itself are held away from it by flows, and the question of what thermodynamics says about systems maintained in that condition has produced several theories rather than one.

## Near equilibrium

Close to equilibrium, the situation is tractable and well understood. Flows respond linearly to the forces driving them — heat flux proportional to temperature gradient, current to voltage — and **[Lars Onsager](#onsager-1931)'s reciprocal relations** (1931, and the Nobel Prize in Chemistry in 1968) establish that the matrix of proportionality constants is symmetric: the coefficient coupling one flow to another's driving force equals its counterpart, as a consequence of microscopic reversibility. When time-reversal symmetry is broken, by a magnetic field for instance, the relations take an antisymmetric form due to Onsager and Casimir.

This regime ends where linearity does. Far from equilibrium the force-flow relation is no longer linear, and the structure that makes the near-equilibrium theory work is unavailable.

## The several non-equilibrium thermodynamics

What lies beyond is not a single field. Several frameworks compete, with different primitives and different domains of claimed validity:

- **Classical Irreversible Thermodynamics**, the Onsager–Prigogine–de Groot–Mazur lineage, extending equilibrium quantities to local regions assumed to be in local equilibrium.
- **Extended Irreversible Thermodynamics** (Jou, Casas-Vázquez, Lebon), which promotes the fluxes themselves to independent variables.
- **Rational Extended Thermodynamics** (Müller and Ruggeri) and **Rational Thermodynamics** (Truesdell, Coleman and Noll), building from continuum-mechanical axioms.
- **GENERIC** (Grmela and Öttinger), a formalism separating reversible and irreversible parts of the dynamics.
- **Maximum and steepest entropy production** approaches (Beretta among others).
- **Stochastic thermodynamics**, the newest and the subject of the final section here.

These disagree technically, not merely in emphasis, and unification attempts exist — which is itself evidence that the field is not unified.

## Prigogine, in three parts

[Ilya Prigogine](/positioning/persons/p/prigogine/) received the Nobel Prize in Chemistry in 1977 and, through [*Order Out of Chaos*](#prigogine-1984) with [Isabelle Stengers](#prigogine-1984), became the most widely read figure in this territory. His work is usually received as a single body, and its parts have fared very differently.

**Dissipative structures.** The claim that systems held far from equilibrium by a flow of energy can spontaneously form and maintain ordered structures — convection cells, chemical oscillations, the Brusselator model — is his best-known result. The patterns are well established; his general theory of them is disputed. [Joel Keizer and Ronald Fox](#keizer-1974) (1974) and [Fox](#fox-1980) (1980) gave counterexamples to its stability criterion, and [Philip Anderson and Daniel Stein](#anderson-1987) (1987) held that no such theory exists.

**Minimum entropy production.** The principle that a system near equilibrium settles into the state of least entropy production has a narrower validity than its fame suggests. It holds in the linear regime and requires the phenomenological coefficients to be constant, as Prigogine himself said, a condition critics have argued no real material satisfies. [Landauer](#landauer-1975) produced a counterexample in 1975 involving simple electrical resistances, and the traditional proof has been argued to be incorrect outright — in [*Technical Physics Letters*](#mamedov-2003) (2003) and in a critical analysis in the [*International Journal of Heat and Mass Transfer*](#bertola-2008) (2008).

**Fundamental irreversibility.** Prigogine's broader claim — that irreversibility is not a statistical or emergent feature but a fundamental property of nature, requiring a reformulation of dynamics itself — is a minority position. The detailed critique is [Jean Bricmont](#bricmont-1996)'s "Science of Chaos or Chaos in Science?" (1996), which defends the classical statistical-mechanical account of irreversibility against it and argues that the case for fundamental irreversibility rests on misreadings of what the mathematics shows. There is a reply literature, including [Näpinen and Müürsepp](#napinen-2002) in *Foundations of Science* (2002), arguing that Bricmont's reading understates the conceptual problem Prigogine was addressing.

The gap between Prigogine's standing with general readers and his standing among specialists in the foundations of physics is unusually wide, and the three parts above are the reason: in the first the patterns are established and the theory disputed, the second is narrow, the third contested in detail.

## Stochastic thermodynamics

The most consequential recent development applies thermodynamic quantities to systems small enough that fluctuations dominate — a colloidal bead in an optical trap, a single molecule being unfolded, a biological motor. Its move is to define heat, work and entropy production **along individual trajectories** rather than only as ensemble averages, which [Ken Sekimoto](#sekimoto-1998) established in the late 1990s. [Udo Seifert](#seifert-2012)'s 2012 review is the standard reference.

Its signature results are the **fluctuation theorems**. The [Crooks](#crooks-1999) fluctuation theorem (1999) relates the probability of a given amount of work in a forward process to the probability of its negative in the time-reversed process; the [Jarzynski](#jarzynski-1997) equality (1997) follows by integrating that relation, and allows equilibrium free-energy differences to be extracted from measurements on processes driven arbitrarily far from equilibrium — a result that surprised the field.

What these say about the second law is narrower than the language around them sometimes suggests — one of the experimental papers below is titled as a demonstration of second-law violations. The theorems quantify the probability of *negative entropy production along a single trajectory*, exponentially suppressed in the entropy produced and so negligible for anything macroscopic; the second law is recovered exactly as a statement about averages, which the theorems themselves imply. They **refine** it from an inequality about averages into an equality about distributions.

Experimental confirmation is extensive: the Jarzynski equality tested by unfolding RNA with optical tweezers ([Liphardt and colleagues](#liphardt-2002), 2002), the Crooks theorem verified in RNA folding ([Collin and colleagues](#collin-2005), 2005), and a colloidal bead in a translating trap demonstrating trajectory-level negative entropy production ([Wang and colleagues](#wang-2002), 2002).

A further result is the **thermodynamic uncertainty relation** ([Barato and Seifert](#barato-2015), 2015; general proof by [Gingrich, Horowitz, Perunov and England](#gingrich-2016), 2016): in a non-equilibrium steady state, the relative fluctuation of any current is bounded by the entropy production. Precision costs dissipation, quantitatively. Its significance is that it is a constraint **not derivable from the second law** — genuinely new physics rather than a reinterpretation. Its scope is bounded: it holds for classical Markovian dynamics in steady state, is violated in quantum systems and under time-dependent driving, and has generated a family of generalisations with differing validity conditions.

The field has its own open questions. The definition of heat along a trajectory carries an ambiguity under multiplicative noise — the Itô versus Stratonovich choice — and has been argued to yield second-law violations when kinetic coefficients depend on the system variables. The Jarzynski equality's convergence is dominated by rare trajectories, which is a practical limitation and arguably a foundational one. And whether the framework extends cleanly to quantum systems inherits an unresolved problem: there is no uncontroversial definition of work in quantum mechanics.

For small systems, stochastic thermodynamics has largely superseded the earlier non-equilibrium frameworks: it is not another entry in the list above but the setting in which most current work on the mesoscale is done.

## References

- <span id="anderson-1987"></span>**[Anderson, P. W.](/positioning/persons/a/anderson/)** and Daniel L. Stein (1987). [Broken symmetry, emergent properties, dissipative structures, life: are they related?](https://doi.org/10.1007/978-1-4613-0883-6_24) In F. Eugene Yates (ed.), *Self-Organizing Systems: The Emergence of Order*, 445–457. New York: Plenum.
- <span id="barato-2015"></span>**Barato, Andre C.** and Udo Seifert (2015). [Thermodynamic uncertainty relation for biomolecular processes](https://doi.org/10.1103/PhysRevLett.114.158101). *Physical Review Letters* 114(15): 158101.
- <span id="bertola-2008"></span>**Bertola, V.** and E. Cafaro (2008). [A critical analysis of the minimum entropy production theorem and its application to heat and fluid flow](https://doi.org/10.1016/j.ijheatmasstransfer.2007.06.041). *International Journal of Heat and Mass Transfer* 51(7–8): 1907–1912.
- <span id="bricmont-1996"></span>**[Bricmont, Jean](https://en.wikipedia.org/wiki/Jean_Bricmont)** (1996). [Science of chaos or chaos in science?](https://doi.org/10.1111/j.1749-6632.1996.tb23135.x) *Annals of the New York Academy of Sciences* 775: 131–175. [arXiv:chao-dyn/9603009](https://arxiv.org/abs/chao-dyn/9603009).
- <span id="collin-2005"></span>**Collin, D.**, F. Ritort, C. Jarzynski, S. B. Smith, I. Tinoco and C. Bustamante (2005). [Verification of the Crooks fluctuation theorem and recovery of RNA folding free energies](https://doi.org/10.1038/nature04061). *Nature* 437(7056): 231–234.
- <span id="crooks-1999"></span>**Crooks, Gavin E.** (1999). [Entropy production fluctuation theorem and the nonequilibrium work relation for free energy differences](https://doi.org/10.1103/PhysRevE.60.2721). *Physical Review E* 60(3): 2721–2726.
- <span id="fox-1980"></span>**Fox, Ronald F.** (1980). [The "excess entropy" around nonequilibrium steady states is not a Liapunov function](https://doi.org/10.1073/pnas.77.7.3763). *PNAS* 77(7): 3763–3766.
- <span id="gingrich-2016"></span>**Gingrich, Todd R.**, Jordan M. Horowitz, Nikolay Perunov and Jeremy L. England (2016). [Dissipation bounds all steady-state current fluctuations](https://doi.org/10.1103/PhysRevLett.116.120601). *Physical Review Letters* 116(12): 120601.
- <span id="jarzynski-1997"></span>**[Jarzynski, C.](https://en.wikipedia.org/wiki/Christopher_Jarzynski)** (1997). [Nonequilibrium equality for free energy differences](https://doi.org/10.1103/PhysRevLett.78.2690). *Physical Review Letters* 78(14): 2690–2693.
- <span id="keizer-1974"></span>**Keizer, Joel** and Ronald F. Fox (1974). [Qualms regarding the range of validity of the Glansdorff-Prigogine criterion for stability of non-equilibrium states](https://doi.org/10.1073/pnas.71.1.192). *PNAS* 71(1): 192–196.
- <span id="landauer-1975"></span>**[Landauer, Rolf](/positioning/persons/l/landauer/)** (1975). [Inadequacy of entropy and entropy derivatives in characterizing the steady state](https://doi.org/10.1103/PhysRevA.12.636). *Physical Review A* 12(2): 636–638.
- <span id="liphardt-2002"></span>**Liphardt, Jan**, Sophie Dumont, Steven B. Smith, Ignacio Tinoco and Carlos Bustamante (2002). [Equilibrium information from nonequilibrium measurements in an experimental test of Jarzynski's equality](https://doi.org/10.1126/science.1071152). *Science* 296(5574): 1832–1835.
- <span id="mamedov-2003"></span>**Mamedov, M. M.** (2003). [On the incorrectness of the traditional proof of the Prigogine principle of minimum entropy production](https://doi.org/10.1134/1.1573310). *Technical Physics Letters* 29(4): 340–341.
- <span id="napinen-2002"></span>**Näpinen, Leo** and Peeter Müürsepp (2002). [The concept of chaos in contemporary science: on Jean Bricmont's critique of Ilya Prigogine's ideas](https://doi.org/10.1023/A:1020729714449). *Foundations of Science* 7(4): 465–479.
- <span id="onsager-1931"></span>**[Onsager, Lars](https://en.wikipedia.org/wiki/Lars_Onsager)** (1931). Reciprocal relations in irreversible processes. *Physical Review* [37(4): 405–426](https://doi.org/10.1103/PhysRev.37.405) (I) and [38(12): 2265–2279](https://doi.org/10.1103/PhysRev.38.2265) (II).
- <span id="prigogine-1984"></span>**[Prigogine, Ilya](/positioning/persons/p/prigogine/)** and [Isabelle Stengers](/positioning/persons/s/stengers/) (1984). *Order Out of Chaos: Man's New Dialogue with Nature*. New York: Bantam.
- <span id="seifert-2012"></span>**Seifert, Udo** (2012). [Stochastic thermodynamics, fluctuation theorems and molecular machines](https://doi.org/10.1088/0034-4885/75/12/126001). *Reports on Progress in Physics* 75(12): 126001.
- <span id="sekimoto-1998"></span>**Sekimoto, Ken** (1998). [Langevin equation and thermodynamics](https://doi.org/10.1143/PTPS.130.17). *Progress of Theoretical Physics Supplement* 130: 17–27.
- <span id="wang-2002"></span>**Wang, G. M.**, E. M. Sevick, Emil Mittag, Debra J. Searles and Denis J. Evans (2002). [Experimental demonstration of violations of the second law of thermodynamics for small systems and short time scales](https://doi.org/10.1103/PhysRevLett.89.050601). *Physical Review Letters* 89(5): 050601.

---

See also: [Thermodynamics](/positioning/subjects/t/thermodynamics/) · [The laws and the reduction](/positioning/subjects/t/thermodynamics/the-laws-and-the-reduction/) · [Complex adaptive systems](/positioning/subjects/c/complex-adaptive-systems/) · [Phase transitions](/positioning/subjects/p/phase-transitions/)
