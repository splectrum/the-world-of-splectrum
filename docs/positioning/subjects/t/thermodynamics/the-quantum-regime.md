---
layout: default
lastmod: 2026-12-22
title: "The Quantum Regime"
description: "Quantum thermodynamics, with coherence and entanglement as resources: a family of second laws, negative-cost erasure, thermalisation, and what work means."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Thermodynamics](/positioning/subjects/t/thermodynamics/) > The quantum regime

# The Quantum Regime

Quantum thermodynamics is not thermodynamics applied to small cold things. It is the field that opens when coherence and entanglement are treated as thermodynamic resources in their own right, and several of its results do not reduce to classical statements in any obvious way. Its standard entry points are the reviews by [Vinjanampathy and Anders](#vinjanampathy-2016) (2016) and by [Goold, Huber, Riera, del Rio and Skrzypczyk](#goold-2016) (2016), and the collection [*Thermodynamics in the Quantum Regime*](#binder-2018) (2018).

## A family of second laws

The most striking structural result comes from the resource-theoretic formulation, which rebuilds thermodynamics as a theory of which state transformations are permitted under a restricted set of free operations. [Brandão, Horodecki, Ng, Oppenheim and Wehner](#brandao-2015) showed in 2015 that for microscopic or highly correlated systems undergoing cyclic processes, **a single second law is insufficient**: a one-parameter family of generalised free energies must each be non-increasing, and the familiar second law is the non-increase of one member of that family. The others impose constraints it does not. In the thermodynamic limit the family collapses and the classical statement is recovered — so the extra laws are invisible for macroscopic systems and binding for small ones.

## Erasure at negative cost

[Landauer's](/positioning/subjects/t/thermodynamics/information-and-computation/) bound says erasing a bit costs at least *k*T ln 2. In the quantum case it can be less than zero. [Del Rio, Åberg, Renner, Dahlsten and Vedral](#del-rio-2011) showed in 2011 that an observer whose memory is entangled with the system has *negative conditional entropy* about it, and can extract work while erasing, cooling the environment in the process.

Two conditions make this consistent with the second law. The process is **not cyclic**, and the negative cost is paid for by consuming entanglement, which can only be restored by doing work.

## Thermalisation without a bath

A closed quantum system evolving unitarily never changes its entropy, yet isolated systems are observed to reach thermal equilibrium. The **eigenstate thermalisation hypothesis** — proposed by J. M. Deutsch ([1991](#deutsch-1991)) and [Srednicki](#srednicki-1994) (1994), named and promoted after [Rigol, Dunjko and Olshanii](#rigol-2008)'s numerical work in 2008 — holds that individual energy eigenstates of a generic interacting many-body Hamiltonian already look thermal to local observables. The system serves as its own bath, and equilibrium is a property of the eigenstates rather than something an environment imposes.

It is a hypothesis, not a theorem. It is very well supported numerically and has been proved in restricted settings, but not for generic interacting systems, and it has known classes of exception — integrable systems, many-body localisation, quantum many-body scars, and systems with long-range interactions — each of which is itself an active research area.

Whether this is the same phenomenon as **decoherence** is open. Einselection, in [Zurek](#zurek-2003)'s account, is an *open-system* story about which basis survives environmental monitoring — it answers *which states*. The eigenstate hypothesis is a *closed-system* story with no environment at all, and answers *which values*. Both are driven by entanglement and both concern the emergence of classical-looking behaviour, but they address different questions, and work attempting to bridge them is a research programme rather than a settled identification.

## Coherence as a resource, and the advantage question

**Ergotropy** — introduced by [Allahverdyan, Balian and Nieuwenhuizen](#allahverdyan-2004) in 2004 — is the maximum work extractable from a quantum state by cyclic unitary operations. It decomposes into a part accessible to incoherent operations and a part carried by coherences, which is a definitional result and not in dispute.

Whether this amounts to a thermodynamic *advantage* is another matter. The sceptical case is that the coherence had to be created, and the cost of creating it is frequently left out of the accounting; and that coherence functions as a constraint as well as a resource, obeying second laws of its own, as [Lostaglio, Jennings and Rudolph](#lostaglio-2015) showed.

Experiments exist: [Klatzow and colleagues](#klatzow-2019) reported coherence-enhanced operation in a nitrogen-vacancy-centre engine in 2019, and Kim and colleagues demonstrated superabsorption-based power scaling with entangled qubits in 2022. But "quantum advantage" in a heat engine has no single agreed meaning — advantage in power, in efficiency, in efficiency at maximum power and in the size of fluctuations are different claims, and a device can win on one while losing on another. That there is now a literature on *certifying* quantum enhancement, for instance through violation of the classical thermodynamic uncertainty relation, is itself a sign that bare performance claims were not found convincing.

## What is work?

Underneath all of this sits an unresolved foundational problem: quantum mechanics has no uncontroversial work operator. The standard approach is the two-point measurement scheme, measuring energy before and after a process and taking work to be the difference — but the initial measurement collapses coherences, which is to say it destroys exactly the feature whose thermodynamic role the field is trying to study. Alternative definitions exist and none commands consensus, so the disputes above are partly downstream of a disagreement about what the quantity being disputed is.

## References

- <span id="allahverdyan-2004"></span>**Allahverdyan, A. E.**, R. Balian and Th. M. Nieuwenhuizen (2004). [Maximal work extraction from finite quantum systems](https://doi.org/10.1209/epl/i2004-10101-2). *Europhysics Letters* 67(4): 565–571.
- <span id="binder-2018"></span>**Binder, Felix**, Luis A. Correa, Christian Gogolin, Janet Anders and Gerardo Adesso (eds) (2018). [*Thermodynamics in the Quantum Regime*](https://doi.org/10.1007/978-3-319-99046-0). Fundamental Theories of Physics. Springer International Publishing.
- <span id="brandao-2015"></span>**Brandão, Fernando**, Michał Horodecki, Nelly Ng, Jonathan Oppenheim and Stephanie Wehner (2015). [The second laws of quantum thermodynamics](https://doi.org/10.1073/pnas.1411728112). *Proceedings of the National Academy of Sciences* 112(11): 3275–3279.
- <span id="del-rio-2011"></span>**del Rio, Lídia**, Johan Åberg, Renato Renner, Oscar Dahlsten and Vlatko Vedral (2011). [The thermodynamic meaning of negative entropy](https://doi.org/10.1038/nature10123). *Nature* 474(7349): 61–63.
- <span id="deutsch-1991"></span>**Deutsch, J. M.** (1991). [Quantum statistical mechanics in a closed system](https://doi.org/10.1103/PhysRevA.43.2046). *Physical Review A* 43(4): 2046–2049.
- <span id="goold-2016"></span>**Goold, John**, Marcus Huber, Arnau Riera, Lídia del Rio and Paul Skrzypczyk (2016). [The role of quantum information in thermodynamics — a topical review](https://doi.org/10.1088/1751-8113/49/14/143001). *Journal of Physics A: Mathematical and Theoretical* 49(14): 143001.
- <span id="klatzow-2019"></span>**Klatzow, James**, Jonas N. Becker, Patrick M. Ledingham, Christian Weinzetl, Krzysztof T. Kaczmarek, Dylan J. Saunders, Joshua Nunn, Ian A. Walmsley and others (2019). [Experimental demonstration of quantum effects in the operation of microscopic heat engines](https://doi.org/10.1103/PhysRevLett.122.110601). *Physical Review Letters* 122(11): 110601.
- <span id="lostaglio-2015"></span>**Lostaglio, Matteo**, David Jennings and Terry Rudolph (2015). [Description of quantum coherence in thermodynamic processes requires constraints beyond free energy](https://doi.org/10.1038/ncomms7383). *Nature Communications* 6: 6383.
- <span id="rigol-2008"></span>**Rigol, Marcos**, Vanja Dunjko and Maxim Olshanii (2008). [Thermalization and its mechanism for generic isolated quantum systems](https://doi.org/10.1038/nature06838). *Nature* 452(7189): 854–858.
- <span id="srednicki-1994"></span>**Srednicki, Mark** (1994). [Chaos and quantum thermalization](https://doi.org/10.1103/PhysRevE.50.888). *Physical Review E* 50(2): 888–901.
- <span id="vinjanampathy-2016"></span>**Vinjanampathy, Sai** and Janet Anders (2016). [Quantum thermodynamics](https://doi.org/10.1080/00107514.2016.1201896). *Contemporary Physics* 57(4): 545–579.
- <span id="zurek-2003"></span>**[Zurek, Wojciech H.](/positioning/persons/z/zurek/)** (2003). [Decoherence, einselection, and the quantum origins of the classical](https://doi.org/10.1103/RevModPhys.75.715). *Reviews of Modern Physics* 75(3): 715–775. Quoted from the [arXiv version](https://arxiv.org/abs/quant-ph/0105127v3).

---

See also: [Thermodynamics](/positioning/subjects/t/thermodynamics/) · [Information and computation](/positioning/subjects/t/thermodynamics/information-and-computation/) · [Relational quantum mechanics](/positioning/subjects/r/relational-quantum-mechanics/) · [What entropy is](/positioning/subjects/t/thermodynamics/what-entropy-is/)
