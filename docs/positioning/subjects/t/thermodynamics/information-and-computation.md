---
layout: default
lastmod: 2026-12-24
title: "Information and computation"
description: "Maxwell's demon, Szilard's engine and Landauer's principle that erasing a bit has a cost: experiments, the dispute, and the thermodynamics of computation."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Thermodynamics](/positioning/subjects/t/thermodynamics/) > Information and computation

# Information and computation

The thought that information has thermodynamic standing began as a puzzle about whether the second law could be cheated, and became a field with experimental results and a live foundational argument about what those results establish.

## The demon

[Maxwell](#maxwell-1867) posed it in a letter to Peter Guthrie Tait in December 1867, wanting, in his words, "to pick a hole" in the second law. Imagine a vessel of gas divided by a partition with a small door, and a being able to see individual molecules. It opens the door for fast molecules going one way and slow ones the other, does no work in operating a frictionless massless slide, and produces a temperature difference from nothing. The second law is broken by observation and timing alone.

Maxwell called it a "finite being"; the name demon was introduced by [William Thomson](#thomson-1874) in *Nature* in 1874, in the sense of the Greek *daimon*, a background agent rather than a malevolent one. The public presentation came four years after the letter, in [*Theory of Heat*](#maxwell-1871) (1871). The demon's purpose, [Maxwell](#maxwell-1911) wrote to Tait in an undated letter, was "To show that the 2nd Law of Thermodynamics has only a statistical certainty."

**[Leó Szilárd](#szilard-1929)** sharpened it in 1929 by reducing the demon to a single molecule in a box with a movable partition, and identifying the crucial step as *measurement*: knowing which side the molecule is on is what allows work to be extracted. The second law would be saved, he argued, if acquiring that knowledge carried a compensating entropy cost. That reframing turned the puzzle from a question about mechanical arrangements into a question about information.

What made the question answerable was a measure. [Claude Shannon](#shannon-1948)'s "A Mathematical Theory of Communication" (1948) quantified information as surprise — a message's content is the improbability of receiving it, and the average over a source is an entropy whose formula is the one [Gibbs](/positioning/persons/g/gibbs/) had written for statistical mechanics. The familiar story that von Neumann suggested the name — "no one knows what entropy really is, so in a debate you will always have the advantage" ([Tribus and McIrvine](#tribus-1971), 1971) — is one that Shannon himself, asked in [1982](#shannon-1982), did not believe; other uses of the word are told under [entropy](/positioning/subjects/e/entropy/). Whether the shared name marks a shared quantity is the question [the entropy page](/positioning/subjects/t/thermodynamics/what-entropy-is/) sets out; what is not in doubt is that after 1948 there was something definite for a thermodynamic cost to be a cost *of*.

## Landauer's principle

[Rolf Landauer](#landauer-1961) proposed in 1961, writing about computers and not about the demon, that the thermodynamic cost lies in **erasure**: resetting a bit to a standard state in an environment at temperature T dissipates at least *k*T ln 2 of energy. On this principle logically irreversible operations have an unavoidable thermodynamic price; logically reversible ones do not.

[Charles Bennett](#bennett-1982) drew the consequence for the demon in 1982. Measurement, he argued, can in principle be done without cost, but the demon's memory must be reset before the cycle can repeat, and that erasure costs at least what the demon gained. On this account the apparent violation is an artefact of not closing the cycle. This became the standard answer. Oliver Penrose had reached effectively the same answer in 1970; Bennett arrived at it independently. [Bennett](#bennett-1973) had also shown, in 1973, that computation can in principle be performed reversibly, so that, on Landauer's principle, the cost attaches specifically to information destruction rather than to computation as such.

The bound has been confirmed experimentally. [Bérut and colleagues](#berut-2012) (2012) manipulated a single colloidal particle in a double-well potential and measured dissipated heat approaching *k*T ln 2 in the slow-cycle limit; subsequent work has probed it with single spins and in quantum many-body settings.

## The dispute over what the principle establishes

Experimental confirmation of the bound and the claim that the bound exorcises the demon are different claims, and the second is contested.

**[John Earman](#earman-1998) and [John Norton](#earman-1998)** argued in "Exorcist XIV: The Wrath of Maxwell's Demon" (in two parts, [1998](#earman-1998) and [1999](#earman-1999)) and [Norton](#norton-2005) in "Eaters of the Lotus" (2005) that Landauer's principle is neither necessary nor sufficient for the exorcism. Their charge is circularity in the standard derivations: the erasure cost is derived by assuming the second law holds, and the cost is then invoked to explain why the second law holds. If the second law is not assumed, they add, the principle needs an independent justification, and they find none in the literature. In the 2005 paper Norton holds further that the general arguments for the principle itself fail: it can be proved only for a restricted class of erasure processes. He also presses, in ["Waiting for Landauer"](#norton-2011) (2011), that the derivations mishandle fluctuations in the erasure process itself — that at the scale where a single bit is being erased, the thermal fluctuations are of the same order as the effect, and treating the process as a smooth quasi-static compression assumes what needs showing.

**[Owen Maroney](#maroney-2005)** argued separately (2005) that Landauer's account of erasure is essentially correct, against Earman and Norton, but has been wrongly generalised: a logically irreversible operation can in principle be carried out in a thermodynamically reversible way, information and entropy are conceptually different, and information processing is not needed to resolve the demon.

**[Bennett](#bennett-2003) replied in 2003**, conceding a substantial part of the logical point while denying the conclusion: Landauer's principle is, he wrote, "in a sense … a straightforward consequence or restatement of the Second Law", not an independent proof of it — but it retains "considerable pedagogic and explanatory power": it corrects, he argued, the belief that every elementary act of information processing, measurement included, has an intrinsic cost. Bennett is answering the earlier Earman–Norton papers, and [Norton](#norton-2005)'s 2005 paper then argues that Bennett's extension of the account fails in its turn.

**[James Ladyman](#ladyman-2007), [Stuart Presnell](#ladyman-2007), [Anthony Short](#ladyman-2007) and [Berry Groisman](#ladyman-2007)** (2007) defend a qualitative version of the principle and clarify what it quantitatively asserts, granting the second law as a premise rather than deriving it; **[Ladyman](#ladyman-2013) and [Katie Robertson](#ladyman-2013)** replied to Norton directly in 2013. A different constructive route runs through **Takahiro Sagawa and Masahito Ueda**, who formulated a generalised second law incorporating measurement and feedback — treating the demon's information explicitly in the accounting rather than arguing about erasure.

The standard anthology is [Harvey Leff](#leff-2003) and [Andrew Rex](#leff-2003)'s *Maxwell's Demon 2* (2003), which collects the primary literature on both sides.

## The thermodynamics of computation

A distinct field has grown from the same root. Information thermodynamics in the sense above concerns single bits and single demons. The thermodynamics of computation concerns the entropic costs of *computational structures* — circuits, logically reversible circuits, information ratchets, Turing machines.

[David Wolpert](#wolpert-2019)'s "The stochastic thermodynamics of computation" (2019) is a review of the field, and makes a historical point about why it changed: the earlier thermodynamics of computation was built on equilibrium statistical mechanics because that was the tool available, while the questions were about processes far from equilibrium. Stochastic thermodynamics, on this account, supplies what was missing.

## References

- <span id="bennett-1973"></span>**[Bennett, Charles H.](/positioning/persons/b/bennett/)** (1973). [Logical reversibility of computation](https://doi.org/10.1147/rd.176.0525). *IBM Journal of Research and Development* 17(6): 525–532.
- <span id="bennett-1982"></span>**[Bennett, Charles H.](/positioning/persons/b/bennett/)** (1982). [The thermodynamics of computation — a review](https://doi.org/10.1007/BF02084158). *International Journal of Theoretical Physics* 21(12): 905–940.
- <span id="bennett-2003"></span>**[Bennett, Charles H.](/positioning/persons/b/bennett/)** (2003). [Notes on Landauer's principle, reversible computation, and Maxwell's Demon](https://doi.org/10.1016/S1355-2198%2803%2900039-X). *Studies in History and Philosophy of Modern Physics* 34(3): 501–510.
- <span id="berut-2012"></span>**Bérut, Antoine**, Artak Arakelyan, Artyom Petrosyan, Sergio Ciliberto, Raoul Dillenschneider and Eric Lutz (2012). [Experimental verification of Landauer's principle linking information and thermodynamics](https://doi.org/10.1038/nature10872). *Nature* 483(7388): 187–189.
- <span id="earman-1998"></span>**[Earman, John](https://en.wikipedia.org/wiki/John_Earman)** and [John D. Norton](https://en.wikipedia.org/wiki/John_D._Norton) (1998). [Exorcist XIV: the wrath of Maxwell's demon. Part I. From Maxwell to Szilard](https://doi.org/10.1016/S1355-2198%2898%2900023-9). *Studies in History and Philosophy of Modern Physics* 29(4): 435–471.
- <span id="earman-1999"></span>**[Earman, John](https://en.wikipedia.org/wiki/John_Earman)** and [John D. Norton](https://en.wikipedia.org/wiki/John_D._Norton) (1999). [Exorcist XIV: the wrath of Maxwell's demon. Part II. From Szilard to Landauer and beyond](https://doi.org/10.1016/S1355-2198%2898%2900026-4). *Studies in History and Philosophy of Modern Physics* 30(1): 1–40.
- <span id="ladyman-2007"></span>**[Ladyman, James](https://en.wikipedia.org/wiki/James_Ladyman)**, Stuart Presnell, Anthony J. Short and Berry Groisman (2007). [The connection between logical and thermodynamic irreversibility](https://doi.org/10.1016/j.shpsb.2006.03.007). *Studies in History and Philosophy of Modern Physics* 38(1): 58–79.
- <span id="ladyman-2013"></span>**[Ladyman, James](https://en.wikipedia.org/wiki/James_Ladyman)** and Katie Robertson (2013). [Landauer defended: reply to Norton](https://doi.org/10.1016/j.shpsb.2013.02.005). *Studies in History and Philosophy of Modern Physics* 44(3): 263–271.
- <span id="landauer-1961"></span>**[Landauer, Rolf](/positioning/persons/l/landauer/)** (1961). [Irreversibility and heat generation in the computing process](https://doi.org/10.1147/rd.53.0183). *IBM Journal of Research and Development* 5(3): 183–191.
- <span id="leff-2003"></span>**Leff, Harvey S.** and Andrew F. Rex (eds) (2003). [*Maxwell's Demon 2: Entropy, Classical and Quantum Information, Computing*](https://doi.org/10.1201/9781420033991).
- <span id="maroney-2005"></span>**Maroney, O. J. E.** (2005). [The (absence of a) relationship between thermodynamic and logical reversibility](https://doi.org/10.1016/j.shpsb.2004.11.006). *Studies in History and Philosophy of Modern Physics* 36(2): 355–374. [arXiv:physics/0406137](https://arxiv.org/abs/physics/0406137).
- <span id="maxwell-1867"></span>**[Maxwell, James Clerk](/positioning/persons/m/maxwell/)**. Letter to [Peter Guthrie Tait](https://en.wikipedia.org/wiki/Peter_Guthrie_Tait), 11 December 1867. In Cargill Gilston Knott, [*Life and Scientific Work of Peter Guthrie Tait*](https://archive.org/details/lifescientificwo00knotuoft), 213–214. Cambridge: Cambridge University Press, 1911.
- <span id="maxwell-1871"></span>**[Maxwell, James Clerk](/positioning/persons/m/maxwell/)** (1871). *Theory of Heat*. London: Longmans, Green.
- <span id="maxwell-1911"></span>**[Maxwell, James Clerk](/positioning/persons/m/maxwell/)**. Undated letter to [Peter Guthrie Tait](https://en.wikipedia.org/wiki/Peter_Guthrie_Tait) ("Concerning Demons"). In Cargill Gilston Knott, [*Life and Scientific Work of Peter Guthrie Tait*](https://archive.org/details/lifescientificwo00knotuoft), 214–215. Cambridge: Cambridge University Press, 1911.
- <span id="norton-2005"></span>**[Norton, John D.](https://en.wikipedia.org/wiki/John_D._Norton)** (2005). [Eaters of the lotus: Landauer's principle and the return of Maxwell's demon](https://doi.org/10.1016/j.shpsb.2004.12.002). *Studies in History and Philosophy of Modern Physics* 36(2): 375–411.
- <span id="norton-2011"></span>**[Norton, John D.](https://en.wikipedia.org/wiki/John_D._Norton)** (2011). [Waiting for Landauer](https://doi.org/10.1016/j.shpsb.2011.05.002). *Studies in History and Philosophy of Modern Physics* 42(3): 184–198.
- <span id="shannon-1948"></span>**[Shannon, Claude E.](/positioning/persons/s/shannon/)** (1948). [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal* 27(3): 379–423 (July) and [27(4): 623–656](https://doi.org/10.1002/j.1538-7305.1948.tb00917.x) (October).
- <span id="shannon-1982"></span>**[Shannon, Claude E.](/positioning/persons/s/shannon/)** (1982). [Oral history](https://ethw.org/Oral-History:Claude_E._Shannon). Interview by Robert Price, 28 July 1982. IEEE History Center.
- <span id="szilard-1929"></span>**[Szilard, Leo](https://en.wikipedia.org/wiki/Leo_Szilard)** (1929). [Über die Entropieverminderung in einem thermodynamischen System bei Eingriffen intelligenter Wesen](https://doi.org/10.1007/BF01341281). *Zeitschrift für Physik* 53(11–12): 840–856.
- <span id="thomson-1874"></span>**[Thomson, William](https://en.wikipedia.org/wiki/Lord_Kelvin)** (1874). [Kinetic theory of the dissipation of energy](https://doi.org/10.1038/009441c0). *Nature* 9(232): 441–444.
- <span id="tribus-1971"></span>**[Tribus, Myron](https://en.wikipedia.org/wiki/Myron_Tribus)** and Edward C. McIrvine (1971). [Energy and information](https://doi.org/10.1038/scientificamerican0971-179). *Scientific American* 225(3): 179–188.
- <span id="wolpert-2019"></span>**[Wolpert, David H.](/positioning/persons/w/wolpert/)** (2019). [The stochastic thermodynamics of computation](https://doi.org/10.1088/1751-8121/ab0850). *Journal of Physics A: Mathematical and Theoretical* 52(19): 193001.

---

See also: [Thermodynamics](/positioning/subjects/t/thermodynamics/) · [Entropy](/positioning/subjects/e/entropy/) · [Away from equilibrium](/positioning/subjects/t/thermodynamics/away-from-equilibrium/)
