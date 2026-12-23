---
layout: default
lastmod: 2026-12-22
title: "Phase Transitions"
description: "Phase transitions: the Ising model, Landau theory, universality at critical points, the renormalisation group, and the Batterman–Butterfield dispute."
index_name: "Phase transitions"
field: "physics"
summary: "Phase transitions are matter changing state: water boiling, iron magnetising, an alloy ordering. Physics distinguishes first-order transitions, with latent heat and coexisting phases, from continuous transitions, with their critical points, critical exponents and order parameters. Systems with little in common fall into a few universality classes, explained by the renormalisation group, and the limits involved are at the centre of the Batterman–Butterfield dispute over emergence and reduction."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Phase transitions

# Phase Transitions

{% include subject-summary.html %}

First-order transitions, boiling among them, show two phases side by side, an interface, an abrupt jump. Continuous transitions are stranger and became the field's central subject. At a critical point, such as the temperature at which a ferromagnet loses its magnetism or the point where liquid and gas cease to differ, fluctuations grow to every scale and quantities diverge by power laws, while the *order parameter*, a quantity such as magnetisation or a density difference, goes continuously to zero with a change of symmetry rather than jumping. The field built around these phenomena, phase transitions and critical phenomena, produced what is widely regarded as among twentieth-century physics' most consequential findings about how levels of description relate.

---

## The field's development

The canonical object is the [Ising model](https://en.wikipedia.org/wiki/Ising_model) — spins on a lattice, each interacting with its neighbours — and the founding exact result is [Onsager](#onsager-1944)'s solution of the two-dimensional case (1944), which settled that a genuine transition can arise at all from a finite-range interacting model. The general framework came from [Landau](https://en.wikipedia.org/wiki/Lev_Landau): order parameters and symmetry as the organising concepts, with mean-field theory as the workhorse approximation. Mean-field's quantitative failure is the field's productive crisis — it predicts critical exponents, and experiment returns different ones — and the steps out of the crisis set up everything below: [Widom](#widom-1965)'s scaling hypothesis (1965) showed the exponents obey exact relations among themselves, as if governed by a single underlying scale-invariance, before anyone could say why.

## Universality

The discovery is called universality, and it is an experimental fact before it is a doctrine. Measure the critical exponents of a liquid-gas system at its critical point; measure those of a uniaxial ferromagnet — a different material, different forces, different constituents. The numbers are *identical*. Systems with little in common at the micro-level fall into a small number of **universality classes**, and membership is fixed by remarkably little: the spatial dimensionality, the symmetry of the order parameter, and the range of the interactions, since long-range forces change the class. Everything else about the microscopic details — the lattice structure, the strength of the couplings, the chemistry — makes no difference to the critical behaviour. Where physics expected the macro to depend on the micro, it found, at criticality, a quantified and measurable independence.

## The mechanism — the renormalisation group

Universality was explained, not just observed. [Leo Kadanoff](#kadanoff-1966)'s block-spin picture (1966) made [Widom](#widom-1965)'s scaling intuitive: average a magnet's spins over blocks, treat each block as a new spin, and repeat — the system viewed at successively coarser scales. [Kenneth Wilson](#wilson-1971) turned the picture into machinery (1971; Nobel Prize 1982): under this repeated coarse-graining, systems trace a flow, and at criticality the flow runs to a *fixed point*. Different microscopic systems flow to the *same* fixed point, and the critical behaviour is a property of the fixed point, not of the starting system — which is the mechanism of universality. The micro-details that distinguish the systems are, in the technical vocabulary, **irrelevant operators**: contributions that shrink away under the flow. The word is exact — the scheme does not merely ignore the details; it shows they do not matter to the critical behaviour, and says which ones.

On the reading [Batterman](#batterman-2002) gives it (the dispute below), what the renormalisation group delivers, in the vocabulary of levels, is an account of macro-autonomy: that the same macro-behaviour arises across different micro-constitutions is not asserted as a mystery of levels but exhibited — with the analysis showing why a description in order-parameter language succeeds without tracking the constituents. Symmetry breaking, the companion concept ([Anderson](#anderson-1972)'s "More is Different" made it the emblem of level-autonomy), enters the same story: the ordered phase has less symmetry than the laws that govern it, and on Anderson's reading its description needs vocabulary — the order parameter — that the micro-level does not use.

## The wider family

"Phase transition" reaches past equilibrium criticality. [Kosterlitz–Thouless](https://en.wikipedia.org/wiki/Berezinskii%E2%80%93Kosterlitz%E2%80%93Thouless_transition) transitions are topological — order changing without an order parameter in the usual sense (Nobel Prize 2016). Quantum phase transitions occur at zero temperature, driven by quantum rather than thermal fluctuations. Non-equilibrium transitions — [Prigogine](/positioning/persons/p/prigogine/)'s dissipative structures the classic case — arise in driven systems far from equilibrium. And the vocabulary has an extensive life beyond physics: percolation thresholds, epidemic transitions, abrupt transitions in networks, the criticality hypothesis in neuroscience, and [Bak](/positioning/persons/b/bak/)'s [self-organised criticality](/positioning/subjects/c/complex-adaptive-systems/) — systems that tune themselves to the critical state.

## The philosophical dispute

The field hosts a sharply defined philosophical debate, because here both sides argue over mathematics they share.

[Robert Batterman](#batterman-2002) (*The Devil in the Details*, 2002, and the universality papers since) reads the physics as vindicating a distinctive, non-reductive form of explanation: *asymptotic reasoning*. Universality is explained by what survives as information is systematically excluded, and the explanation essentially involves singular limits — the thermodynamic limit in which the number of constituents goes to infinity, where alone the mathematics of the transition (non-analyticity) strictly lives. On his reading, neither the reductionist framing nor the classical emergentist one captures what limit-explanations do; his own framing of the field's lesson is that universality explains precisely by showing which micro-details never needed deriving.

[Jeremy Butterfield](#butterfield-2011) ("Less is Different: Emergence and Reduction Reconciled," 2011) answers that the drama is unnecessary: emergence — novel and robust behaviour at the limit — and reduction are compatible, the infinite limit a convenience rather than a metaphysical necessity, with the relevant behaviour already approximated at large finite size. A body of work alongside — Callender, Menon, Palacios, Wu — presses the same line against the essential-idealisation reading: real systems are finite, real transitions happen, and the physics does not need the actual infinity the strong reading leans on. The dispute — whether limit-idealisations are *essential* to the explanation or eliminable conveniences — is live and technical.

---

## Persons

[Anderson](/positioning/persons/a/anderson/) — symmetry breaking, "More is Different"; [Prigogine](/positioning/persons/p/prigogine/) — dissipative structures; [Bak](/positioning/persons/b/bak/) — self-organised criticality. The field's other principals are external: [Kenneth Wilson](https://en.wikipedia.org/wiki/Kenneth_G._Wilson) (the renormalisation group), [Leo Kadanoff](https://en.wikipedia.org/wiki/Leo_Kadanoff) (block spins), [Michael Fisher](https://en.wikipedia.org/wiki/Michael_Fisher) (critical phenomena), Robert Batterman and [Jeremy Butterfield](https://en.wikipedia.org/wiki/Jeremy_Butterfield) (the philosophical dispute), [Robert Laughlin](https://en.wikipedia.org/wiki/Robert_B._Laughlin) (emergent protectorates).

## References

- <span id="anderson-1972"></span>**[Anderson, P. W.](/positioning/persons/a/anderson/)** (1972). [More is different: broken symmetry and the nature of the hierarchical structure of science](https://doi.org/10.1126/science.177.4047.393). *Science* 177(4047): 393–396.
- <span id="batterman-2002"></span>**Batterman, Robert W.** (2002). [*The Devil in the Details*](https://doi.org/10.1093/0195146476.001.0001). Oxford: Oxford University Press.
- <span id="butterfield-2011"></span>**[Butterfield, Jeremy](https://en.wikipedia.org/wiki/Jeremy_Butterfield)** (2011). [Less is different: emergence and reduction reconciled](https://doi.org/10.1007/s10701-010-9516-1). *Foundations of Physics* 41(6): 1065–1135.
- <span id="kadanoff-1966"></span>**[Kadanoff, Leo P.](https://en.wikipedia.org/wiki/Leo_Kadanoff)** (1966). [Scaling laws for Ising models near *T*<sub>c</sub>](https://doi.org/10.1103/PhysicsPhysiqueFizika.2.263). *Physics Physique Fizika* 2(6): 263–272.
- <span id="onsager-1944"></span>**[Onsager, Lars](https://en.wikipedia.org/wiki/Lars_Onsager)** (1944). [Crystal statistics. I. A two-dimensional model with an order-disorder transition](https://doi.org/10.1103/PhysRev.65.117). *Physical Review* 65(3–4): 117–149.
- <span id="widom-1965"></span>**[Widom, Benjamin](https://en.wikipedia.org/wiki/Benjamin_Widom)** (1965). [Equation of state in the neighborhood of the critical point](https://doi.org/10.1063/1.1696618). *Journal of Chemical Physics* 43(11): 3898–3905.
- <span id="wilson-1971"></span>**[Wilson, Kenneth G.](https://en.wikipedia.org/wiki/Kenneth_G._Wilson)** (1971). Renormalization group and critical phenomena. [I. Renormalization group and the Kadanoff scaling picture](https://doi.org/10.1103/PhysRevB.4.3174); [II. Phase-space cell analysis of critical behavior](https://doi.org/10.1103/PhysRevB.4.3184). *Physical Review B* 4(9): 3174–3183, 3184–3205.

See also: [Complex adaptive systems](/positioning/subjects/c/complex-adaptive-systems/) · [Bedau](/positioning/persons/b/bedau/) · [Kim](/positioning/persons/k/kim/) · [Emergence](/positioning/subjects/e/emergence/)
