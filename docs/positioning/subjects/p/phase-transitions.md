---
layout: default
lastmod: 2026-12-31
title: "Phase Transitions"
description: "Phase transitions: latent heat, the critical point, universality, symmetry breaking, percolation, uses outside physics, and the infinite limit."
index_name: "Phase transitions"
field: "physics"
summary: "A phase transition is a change of state, such as water boiling or iron becoming magnetic."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Phase transitions

# Phase Transitions

{% include subject-summary.html %}

Ice, water and steam are three **phases** of one substance. The molecules are the same, and yet as ice they hold together in a crystal and as steam they fly apart. A **phase transition** is the change from one such form to another. The word covers states of order too, as when iron becomes magnetic. The study belongs to physics, where it asks how very many small parts can all at once behave in a new way, and why quite different materials do it alike.

---

## Two kinds of transition

**First-order transitions** come with a jump, in density for instance. Ice in a drink keeps it near zero until the last piece has melted. The heat that flows in goes into melting and not into warming, and is called **latent heat**. While the change goes on, both phases are there side by side.

**Continuous transitions** have no jump. When iron is heated its magnetism grows weaker and weaker, until at a certain temperature, the *Curie point*, it is gone. On cooling it comes back, just as gradually.

**The order parameter.** In the 1930s [Lev Landau](#landau-1936) described such changes by one quantity, which is zero in one phase and not in the other. For a magnet it is the strength of the magnetisation, for a fluid the difference in density between liquid and vapour. In a first-order transition it jumps. In a continuous one it grows from nothing.

---

## The critical point

A map with temperature on one side and pressure on the other shows where water is ice, liquid or vapour (a **phase diagram**). The line between liquid and vapour does not run on for ever. It ends at the **critical point**, and beyond it there is only one fluid, neither liquid nor vapour. Near this point bubbles and drops of all sizes are mixed, from the very small to the visible, and a clear fluid turns milky (**critical opalescence**; [Kenneth Wilson](#wilson-1983)). Parts that are far apart then change together. How far this reaches is the **correlation length**, and at the critical point it has no limit. For a magnet the Curie point is a critical point in this sense.

---

## A simple magnet: the Ising model

What does it take for many parts to fall into line? Think of a crowd in which everybody looks up or down and tends to do as their neighbours do, while something keeps jostling them. The **Ising model** is made in this way: small arrows on a grid, each up or down, each tending to agree with its neighbours, while heat disturbs them. In a single line of arrows the order does not last at any temperature above absolute zero, showed [Ernst Ising](#ising-1925) (1925). In a plane it does when it is cold enough, showed [Rudolf Peierls](#peierls-1936) (1936), and [Lars Onsager](#onsager-1944) (1944) solved the plane exactly.

---

## Universality

**Critical exponents.** How fast does the order disappear as one nears the critical point? This is measured by certain numbers, the exponents. For simple fluids and for certain magnets one of them is about 0.33, and the Ising model in three dimensions gives the same ([Andrea Pelissetto and Ettore Vicari](#pelissetto-2002)). A fluid and a magnet have nothing in common that one could see. That they agree all the same is called **universality**. What counts is the number of dimensions, the kind of order and how far the forces reach, and not what the atoms are ([Leo Kadanoff](#kadanoff-2013)).

**Mean-field theory.** Landau's theory lets each part feel only the average of all the others, and gives 0.5 in place of 0.33. Near the critical point the large and small patches matter, and an average hides them.

**The renormalisation group** explains why different substances agree. Look at a newspaper photograph from further and further away, and the single dots no longer matter. In the same way one takes the arrows of a magnet in blocks, treats each block as one new arrow, and repeats this ([Kadanoff](#kadanoff-1966), 1966). At the critical point the picture looks the same at every step. Much of what distinguishes one substance from another shrinks away, and different substances arrive at the same description. [Kenneth Wilson](#wilson-1971) (1971) made a method of calculation of it.

---

## Order and symmetry

**Symmetry breaking.** An ordered state can have less symmetry than the laws that bring it about. Press straight down on a thin upright stick. Nothing favours any direction, and yet it bends to one side. Water looks the same in every direction, and a crystal of ice does not, though the laws for the molecules prefer none. For [Philip Anderson](/positioning/persons/a/anderson/) ([1972](#anderson-1972)) this shows how a whole of very many parts can have properties that the laws for its parts do not single out. More is told under [emergence](/positioning/subjects/e/emergence/the-types/#in-physics).

**Behaviour that does not depend on the parts.** The sound in a crystal tells little about its atoms, since any crystal carries sound in much the same way. [Robert Laughlin and David Pines](#laughlin-2000) (2000) call a state whose behaviour is settled by its kind of order a **quantum protectorate**, and count superconductors among them.

**A transition without broken symmetry.** Let the arrows on a flat grid point in any direction within the plane, and not only up or down. Then no lasting order is possible above absolute zero, and still there is a transition. Small whirls turning in opposite directions are bound in pairs when it is cold, and come apart at a certain temperature ([Michael Kosterlitz and David Thouless](#kosterlitz-1973), 1973). It is found in very thin films, and is called the *Kosterlitz–Thouless transition*.

**Transitions without heat.** At absolute zero nothing jostles the parts any more. A material can still change its phase when pressure or a magnetic field is changed (a **quantum phase transition**; [Matthias Vojta](#vojta-2003)).

**Glass.** Is glass a phase? A melt that cools gets thicker and thicker until it no longer flows. The temperature at which this happens depends on how fast one cools it. Whether a true transition lies beneath is open ([Ludovic Berthier and Giulio Biroli](#berthier-2011), 2011).

---

## Outside equilibrium and outside physics

**Order in a flow.** Heat a pan of oil from below, and at a certain point regular cells appear in it. They last only as long as heat flows through. [Ilya Prigogine](/positioning/persons/p/prigogine/) called such patterns **dissipative structures**. A sandpile to which grain after grain is added can come of itself to the point where one more sets off a slide of any size, held [Per Bak](/positioning/persons/b/bak/) (**self-organised criticality**). Both have been compared with phases and critical points. How far the likeness goes is told on their pages.

**Percolation.** Scatter metal plates at random on a board between a battery and a bulb. For a long time nothing happens, and then, at a certain share of plates, there is suddenly a path from side to side and the bulb lights. No heat and no forces are needed for such a threshold. [Simon Broadbent and John Hammersley](#broadbent-1957) (1957) set up the theory, and it is used for oil in rock, forest fires and epidemics. The simple form takes each link as independent of its neighbours, which in a fire driven by the wind they are not ([Abbas Ali Saberi](#saberi-2015), 2015).

**Living systems.** In an ant colony the trail to food holds only when enough ants walk it, since the scent fades. Below a certain number of ants there is no trail, and above it there is. [Ricard Solé](/positioning/persons/s/sole/) ([2011](#sole-2011)) describes such thresholds in colonies, in networks of genes, in languages and in ecosystems, with models taken from physics.

**Opinions.** A common opinion or a common word can arise among people who copy their neighbours, much as order arises in a magnet. Universality is the reason to hope that the details do not matter. But people are not particles, and there are far more models than observations, write [Claudio Castellano, Santo Fortunato and Vittorio Loreto](#castellano-2009) (2009) of their own field.

**Critical slowing down.** A lake near the point where it turns from clear to murky recovers more slowly from small disturbances, and this could serve as a warning, proposed [Marten Scheffer and others](#scheffer-2009) (2009). Whoever looks for the sign only in lakes that have already turned will find it by chance as well, objected [Carl Boettiger and Alan Hastings](#boettiger-2012) (2012), and so there will be false alarms.

---

## Does a transition need infinitely many parts?

A kettle holds a finite number of molecules. In the calculation, however, a sharp transition appears only for infinitely many (the **thermodynamic limit**). What then happens in the kettle?

**The limit as essential.** Only with infinitely many parts does one see what different substances have in common, argues [Robert Batterman](#batterman-2002) (2002), and no finite description shows it.

**The limit as a tool.** In a real kettle the change is extremely fast and not strictly sharp, and thermodynamics should not be taken too literally, answers [Craig Callender](#callender-2001) (2001). The infinite system is only a convenient approximation to a large one, adds [John Norton](#norton-2012) (2012). For [Jeremy Butterfield](#butterfield-2011) (2011) something new does appear, and it already appears, and can be derived, for large finite numbers ([Patricia Palacios](#palacios-2024), 2024).

---

## References

- <span id="anderson-1972"></span>**[Anderson, P. W.](/positioning/persons/a/anderson/)** (1972). [More is different: broken symmetry and the nature of the hierarchical structure of science](https://doi.org/10.1126/science.177.4047.393). *Science* 177(4047): 393–396.
- <span id="batterman-2002"></span>**Batterman, Robert W.** (2002). [*The Devil in the Details*](https://doi.org/10.1093/0195146476.001.0001). Oxford: Oxford University Press.
- <span id="berthier-2011"></span>**Berthier, Ludovic** and Giulio Biroli (2011). [Theoretical perspective on the glass transition and amorphous materials](https://arxiv.org/abs/1011.2578). *Reviews of Modern Physics* 83(2): 587–645.
- <span id="boettiger-2012"></span>**Boettiger, Carl** and [Alan Hastings](https://en.wikipedia.org/wiki/Alan_Hastings) (2012). [Early warning signals and the prosecutor's fallacy](https://arxiv.org/abs/1210.1204). *Proceedings of the Royal Society B* 279(1748): 4734–4739.
- <span id="broadbent-1957"></span>**Broadbent, S. R.** and [J. M. Hammersley](https://en.wikipedia.org/wiki/John_Hammersley) (1957). [Percolation processes: I. Crystals and mazes](https://doi.org/10.1017/S0305004100032680). *Mathematical Proceedings of the Cambridge Philosophical Society* 53(3): 629–641.
- <span id="butterfield-2011"></span>**[Butterfield, Jeremy](https://en.wikipedia.org/wiki/Jeremy_Butterfield)** (2011). [Less is different: emergence and reduction reconciled](https://doi.org/10.1007/s10701-010-9516-1). *Foundations of Physics* 41(6): 1065–1135.
- <span id="callender-2001"></span>**[Callender, Craig](https://en.wikipedia.org/wiki/Craig_Callender)** (2001). [Taking thermodynamics too seriously](https://doi.org/10.1016/S1355-2198%2801%2900025-9). *Studies in History and Philosophy of Modern Physics* 32(4): 539–553.
- <span id="castellano-2009"></span>**Castellano, Claudio**, Santo Fortunato and Vittorio Loreto (2009). [Statistical physics of social dynamics](https://arxiv.org/abs/0710.3256). *Reviews of Modern Physics* 81(2): 591–646.
- <span id="ising-1925"></span>**Ising, Ernst** (1925). [Beitrag zur Theorie des Ferromagnetismus](https://doi.org/10.1007/BF02980577). *Zeitschrift für Physik* 31: 253–258.
- <span id="kadanoff-1966"></span>**[Kadanoff, Leo P.](https://en.wikipedia.org/wiki/Leo_Kadanoff)** (1966). [Scaling laws for Ising models near *T*<sub>c</sub>](https://doi.org/10.1103/PhysicsPhysiqueFizika.2.263). *Physics Physique Fizika* 2(6): 263–272.
- <span id="kadanoff-2013"></span>**[Kadanoff, Leo P.](https://en.wikipedia.org/wiki/Leo_Kadanoff)** (2013). [Theories of matter: infinities and renormalization](https://arxiv.org/abs/1002.2985). In Robert Batterman (ed.), *The Oxford Handbook of Philosophy of Physics*. Oxford: Oxford University Press.
- <span id="kosterlitz-1973"></span>**Kosterlitz, J. M.** and D. J. Thouless (1973). [Ordering, metastability and phase transitions in two-dimensional systems](https://doi.org/10.1088/0022-3719/6/7/010). *Journal of Physics C* 6(7): 1181–1203.
- <span id="landau-1936"></span>**[Landau, L.](https://en.wikipedia.org/wiki/Lev_Landau)** (1936). [The theory of phase transitions](https://doi.org/10.1038/138840a0). *Nature* 138: 840–841.
- <span id="laughlin-2000"></span>**[Laughlin, R. B.](https://en.wikipedia.org/wiki/Robert_B._Laughlin)** and [David Pines](https://en.wikipedia.org/wiki/David_Pines) (2000). [The theory of everything](https://doi.org/10.1073/pnas.97.1.28). *PNAS* 97(1): 28–31.
- <span id="norton-2012"></span>**[Norton, John D.](https://en.wikipedia.org/wiki/John_D._Norton)** (2012). [Approximation and idealization: why the difference matters](https://doi.org/10.1086/664746). *Philosophy of Science* 79(2): 207–232.
- <span id="onsager-1944"></span>**[Onsager, Lars](https://en.wikipedia.org/wiki/Lars_Onsager)** (1944). [Crystal statistics. I. A two-dimensional model with an order-disorder transition](https://doi.org/10.1103/PhysRev.65.117). *Physical Review* 65(3–4): 117–149.
- <span id="palacios-2024"></span>**Palacios, Patricia** (2024). [Intertheory relations in physics](https://plato.stanford.edu/entries/physics-interrelate/). *Stanford Encyclopedia of Philosophy* (first published 18 January 2024).
- <span id="peierls-1936"></span>**Peierls, R.** (1936). [On Ising's model of ferromagnetism](https://doi.org/10.1017/S0305004100019174). *Mathematical Proceedings of the Cambridge Philosophical Society* 32(3): 477–481.
- <span id="pelissetto-2002"></span>**Pelissetto, Andrea** and Ettore Vicari (2002). [Critical phenomena and renormalization-group theory](https://arxiv.org/abs/cond-mat/0012164). *Physics Reports* 368(6): 549–727.
- <span id="saberi-2015"></span>**Saberi, Abbas Ali** (2015). [Recent advances in percolation theory and its applications](https://arxiv.org/abs/1504.02898). *Physics Reports* 578: 1–32.
- <span id="scheffer-2009"></span>**[Scheffer, Marten](https://en.wikipedia.org/wiki/Marten_Scheffer)** and others (2009). [Early-warning signals for critical transitions](https://doi.org/10.1038/nature08227). *Nature* 461: 53–59.
- <span id="sole-2011"></span>**Solé, Ricard V.** (2011). [*Phase Transitions*](https://doi.org/10.1515/9781400838929). Princeton: Princeton University Press.
- <span id="vojta-2003"></span>**Vojta, Matthias** (2003). [Quantum phase transitions](https://arxiv.org/abs/cond-mat/0309604). *Reports on Progress in Physics* 66: 2069–2110.
- <span id="wilson-1971"></span>**[Wilson, Kenneth G.](https://en.wikipedia.org/wiki/Kenneth_G._Wilson)** (1971). Renormalization group and critical phenomena. [I. Renormalization group and the Kadanoff scaling picture](https://doi.org/10.1103/PhysRevB.4.3174); [II. Phase-space cell analysis of critical behavior](https://doi.org/10.1103/PhysRevB.4.3184). *Physical Review B* 4(9): 3174–3183, 3184–3205.
- <span id="wilson-1983"></span>**[Wilson, Kenneth G.](https://en.wikipedia.org/wiki/Kenneth_G._Wilson)** (1983). [The renormalization group and critical phenomena](https://doi.org/10.1103/RevModPhys.55.583). *Reviews of Modern Physics* 55(3): 583–600. Nobel lecture, 1982.
