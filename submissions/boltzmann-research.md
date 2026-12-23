# Ludwig Boltzmann — research for the rebuild of the person page

Research note, 2026-12-23, for `docs/positioning/persons/b/boltzmann.md`. Target: 900–1,400 words. Division with Maxwell and Loschmidt: §8.

**Marks:** **[C]** checked in an opened source, named; "via" means quoted as that source gives it, the primary not opened. **[U]** unverified. **[S]** suggestion.

**Sources opened**
- **B1** Uffink, SEP, "Boltzmann's Work in Statistical Physics", https://plato.stanford.edu/entries/statphys-Boltzmann/.
- **B2** Brush, *Dictionary of Scientific Biography*, https://www.encyclopedia.com/people/science-and-technology/physics-biographies/ludwig-boltzmann. **B3** MacTutor, https://mathshistory.st-andrews.ac.uk/Biographies/Boltzmann/ (external biography link).
- **B4** The combinatorial paper (1877), tr. Sharp and Matschinsky, https://doi.org/10.3390/e17041971.
- **B5** The reply to Loschmidt (1877), partial translation in Gallavotti, *Nonequilibrium and Irreversibility*, §6.11, https://arxiv.org/abs/1311.6448. Paraphrase only.
- **B6** "On certain questions of the theory of gases", *Nature*, 28 February 1895, written in English, https://archive.org/details/paper-doi-10_1038_051413b0.
- **B7** *Vorlesungen über Gastheorie* II (1898), §§87–90, German, https://archive.org/details/bub_gb_kzIbAAAAYAAJ. **B8** *Populäre Schriften* (1905), German, https://archive.org/details/populreschrifte02boltgoog. English from B7 and B8 is mine.
- **B9** Burbury, "Boltzmann's minimum function", *Nature*, 22 November 1894, p. 78, https://archive.org/details/paper-doi-10_1038_051078b0.
- **B10** Carroll, "Why Boltzmann Brains Are Bad", https://arxiv.org/abs/1702.00850. **B11** Gibbs, *Elementary Principles* (1902), preface, https://archive.org/details/elementaryprinci00gibbuoft.

---

## 1. Findings status

Replies told as fact and the missing molecular chaos: closed. Open:

| Finding | Resolved here |
|---|---|
| Stefan "had established" the law before teaching him | Wrong: law 1879, derivation 1884. §2 |
| S = k_B ln Ω given as the 1877 result | Wrong: he never wrote it; the form is Planck's. §3 no. 3 |
| Gibbs "independently and in parallel" | Unsourced; Gibbs's preface names Boltzmann. §5 |
| Fluctuation idea given as Boltzmann's own | He credits Dr Schuetz (1895). §3 no. 5 |
| "The standard objection", no name | Eddington 1931. §4 no. 3 |
| "Legacy" section; "one of the deepest open questions" | Cut; facts into the body |
| Illness, manner of death; no biography link | Cut; link B3 |

## 2. Life

- Born Vienna, 20 February 1844. Studied at Vienna under Josef Stefan; Loschmidt, also his teacher, became a lifelong friend. [C, B1, B2]
- Doctorate 1866 [B3] or 1867 [B2].
- Chairs: Graz 1869, mathematical physics; Vienna 1873, mathematics; Graz 1876, experimental physics; Munich about 1890; Vienna 1894, theoretical physics; Leipzig 1900; Vienna again 1902, where he also took over Mach's lectures on philosophy of science. [C, B2, B3]
- Stefan found by experiment that radiation grows as the fourth power of temperature (1879); Boltzmann derived it from the second law and Maxwell's theory in 1884. [C, B2, B3]
- Died Duino, near Trieste, 5 September 1906. [C, B3]

## 3. Key ideas

**1. The problem.** Heat flows from hot to cold, gases mix, and neither undoes itself: the second law. Yet molecules obey mechanics, which has no preferred direction. In 1866 he claimed a purely mechanical proof of the second law; thirty years later he held that it rested on probability. [C, B1]

**2. The Boltzmann equation and the H-theorem (1872).**
- He asked how many molecules have each velocity, and how collisions change those numbers: the Boltzmann equation. "The problems of the mechanical theory of heat are really problems in probability calculus." [C, via B1]
- From it he defined a quantity, later called H, that collisions can only lower until the velocities have Maxwell's distribution. Minus H behaves as entropy, and is defined also for a gas not in equilibrium. "This provides an analytical proof of the Second Law." [C, via B1]
- *The hidden step.* He assumed that molecules about to collide are unrelated to each other, so that collisions are counted by multiplying the numbers of each kind of molecule: the *Stosszahlansatz*, or molecular chaos. He thought it "so simple that one might almost say it is self-evident". [C, via B1] See §4 no. 1.

**3. Entropy as a count (1877).**
- *His example* (B4): seven molecules share seven units of energy. A list saying which molecule has how much he calls a **complexion**; a list saying only how many molecules have each amount is a **state distribution**.
  - All seven units on one molecule: 7 complexions.
  - One unit each: 1 complexion.
  - Three with none, two with one, one with two, one with three: 420 complexions, the most of any.
  - In all 15 state distributions and 1,716 complexions. [C, B4; arithmetic rechecked]
- Each complexion is as likely as any other; a state distribution is likely when many complexions make it up. As in Lotto, "every single quintet is as improbable as the quintet 12345"; uniformity wins "only because there are far more uniform than nonuniform state distributions". [C, B4, quoting his own earlier paper of 1877]
- So: "The initial state in most cases is bound to be highly improbable and from it the system will always rapidly approach a more probable state until it finally reaches the most probable state, i.e., that of the heat equilibrium." Entropy can then be identified "with the probability of the particular state". [C, B4]
- Why the *logarithm*: for two separate systems the counts multiply, while entropies add. [S, standard]
- The energy packets are only a device for counting. [C, B4]
- *The formula.* S = k log W is on his tombstone, "even though he never actually wrote this formula down" [C, B1]. The form with *k* is Planck's [C, B4, translators].

**4. The second law as probable, not certain (1877, 1895).**
- *To Loschmidt (1877).* Reverse every velocity in a mixed gas and it un-mixes: he grants it. But the starting states that lead to mixing are immensely more numerous. Mixed oxygen and nitrogen could separate after a month: not impossible, only so improbable that nobody will see it. The objection, he adds, shows how closely the second law and probability are tied. [C, B5]
- *In Nature (1895).* The H-theorem and the second law "are only theorems of probability". Reversed cases exist; their probability "is not mathematically zero, only extremely small". (pp. 414–415) [C, B6]
- *How long is never?* Two gases in a tenth of a litre would visibly un-mix only after a time enormous even beside 10^(10^10) years. That is as good as never: so long a time would hold many years in which every building of a large city burned by chance on one day, and insurers ignore that (§88, p. 254). [C, B7]
- *Where the direction comes from.* The equations of motion are the same both ways, so the one-sidedness lies "einzig und allein in den Anfangsbedingungen", solely in the initial conditions (§87, p. 251). *His example* (against Ostwald, 1896 [U]): a lottery drum with white balls above and black below. Turning it is pure mechanics, yet the balls only get more mixed, because they started in order (*Populäre Schriften*, pp. 133–134). [C, B7, B8]

**5. Why was the start improbable? (1895, 1898)**
- *One answer:* assume that the world began so. [C, B7, §§87–90]
- *The other,* credited in 1895 to "my old assistant, Dr. Schuetz": the universe as a whole "is, and rests for ever, in thermal equilibrium", but if it is large enough, some region as far from equilibrium as ours is to be expected somewhere (*Nature*, p. 415). [C, B6]
- 1898: such regions are "Einzelwelten", single worlds, in a universe otherwise "todt", dead. For the universe the two directions of time are indistinguishable, as space has no up or down; as we call "down" the way to the Earth's centre, a living being in such a world will call the less probable direction the past (§90, pp. 257–258). A speculation, he says. [C, B7]

**6. Life and entropy.** Living beings struggle not for raw materials, nor for energy, which every body holds in plenty as heat, but "um die Entropie", for the entropy that becomes available as energy passes from the hot Sun to the cold Earth; plants spread their leaves to use the passage. (*Populäre Schriften*, p. 40) [C, B8] The lecture's date, 1886, is [U].

**7. Atoms as a picture.** From the 1880s he called the atomic view an analogy, a picture or model of reality [C, B1]: "away with all dogmatism, either atomistic or anti-atomistic!" (*Gastheorie* I, 1896) [C, via B2].

## 4. Critics and replies

1. **Loschmidt (1876) and Burbury (1894).** Loschmidt: every motion can be reversed, so mechanics alone cannot make entropy always rise. Burbury found where the proof stops: it assumes that colliding molecules meet at random, his "condition A". "The objection is wrong because in your reverse motion condition A is not fulfilled. The proof (is not wrong but) ceases to be applicable by failure of the condition on which it is based" (p. 78). The randomness, he thought, comes from outside disturbances. [C, B9] So the assumption has a direction of its own, from beyond mechanics [C, B1].
   **Uffink on the statistical reply:** "far from satisfactory". A state and its reverse should be equally probable: ignore one as improbable, and the other goes too. His claim to have proved the statistical version is "a gross overstatement". [C, B1]
2. **Ostwald (1895): so much the worse for mechanics.** If the equations run both ways, the mechanical world view cannot explain why nature runs one way. Boltzmann: he forgets the initial conditions; hence the lottery drum. [C, B8, p. 133; Ostwald as Boltzmann reports him] Most scientists accepted atoms only after his death, through work on Brownian motion [C, B2].
3. **Eddington (1931): the fluctuation is too big.** Small departures from equilibrium are far commoner than large ones, so ours should be only just large enough to hold us: "A universe containing mathematical physicists [under these assumptions] will at any assigned date be in the state of maximum disorganization which is not inconsistent with the existence of such creatures." [C, via B10] We see far more order.

Zermelo's recurrence objection (1896): one sentence and a link.

## 5. What other pages attribute to him

- **Seed** `the-arrow-of-time.md` l.18: "independently developing", and S = k_B ln Ω as his: as §1. Report only.
- `gibbs.md` l.22, 26 "independently of and in parallel": Gibbs's preface says the explicit study of a great number of systems and their distribution in phase "is perhaps first found in Boltzmann's paper" of 1871. [C, B11]
- `zermelo.md` l.24, 10^(10^19) years: not found. *Gastheorie* §88 has 10^(10^10).
- `the-laws-and-the-reduction.md`, `price-h.md` l.32, `mach.md`, `schrodinger.md`, `planck.md`: backed.

## 6. References, ready to paste

- <span id="boltzmann-1877a"></span>**Boltzmann, Ludwig** (1877). Bemerkungen über einige Probleme der mechanischen Wärmetheorie. *Sitzungsberichte der Kaiserlichen Akademie der Wissenschaften in Wien, Mathematisch-Naturwissenschaftliche Classe* 75(2). Partial English translation in Giovanni Gallavotti, [*Nonequilibrium and Irreversibility*](https://arxiv.org/abs/1311.6448), §6.11.
- <span id="boltzmann-1895"></span>**Boltzmann, Ludwig** (1895). [On certain questions of the theory of gases](https://doi.org/10.1038/051413b0). *Nature* 51(1322): 413–415.
- <span id="boltzmann-1905"></span>**Boltzmann, Ludwig** (1905). [*Populäre Schriften*](https://archive.org/details/populreschrifte02boltgoog). Leipzig: J. A. Barth.
- <span id="burbury-1894"></span>**[Burbury, S. H.](https://en.wikipedia.org/wiki/Samuel_Hawksley_Burbury)** (1894). [Boltzmann's minimum function](https://doi.org/10.1038/051078a0). *Nature* 51(1308): 78.
- <span id="carroll-2017"></span>**[Carroll, Sean](/positioning/persons/c/carroll/)** (2017). [Why Boltzmann brains are bad](https://arxiv.org/abs/1702.00850). arXiv:1702.00850.
- <span id="eddington-1931"></span>**[Eddington, Arthur](/positioning/persons/e/eddington/)** (1931). [The end of the world: from the standpoint of mathematical physics](https://doi.org/10.1038/127447a0). *Nature* 127(3203): 447–453. Quoted as in Carroll (2017).
- <span id="uffink-2024"></span>**Uffink, Jos** (2024). [Boltzmann's work in statistical physics](https://plato.stanford.edu/entries/statphys-Boltzmann/). *Stanford Encyclopedia of Philosophy* (first published 17 November 2004; substantive revision 10 October 2024).

Keep from the page: 1872, 1877 (the combinatorial paper), 1896, Loschmidt, Zermelo, and Einstein and Perrin if used. Drop Albert, Carroll 2010 and Penrose.

## 7. Open checks and blocked sources

- [U]: the lecture's date; pages of 1877a. Not read directly: the 1872 paper, Ostwald, Eddington.
- Blocked: zobodat.at (Vienna *Sitzungsberichte*); Darrigol 2021 (HAL, Springer).

## 8. Placement and discard

**Who carries what [S].** *Boltzmann:* entropy as a count, the H-theorem, the statistical reply, the improbable start or fluctuation. *Loschmidt:* the reversal argument in his own example; the size of molecules. *Maxwell:* velocity distribution, statistical method, the demon as posed. *Zermelo:* recurrence. *The laws and the reduction:* where the asymmetry comes from, Past Hypothesis. *Information and computation:* Szilard, Landauer, Bennett and the dispute.

**Core:** §3 nos. 2–5, §4 no. 1.

**Discard:** illness, ergodic hypothesis, priority, Lübeck as a scene, later cosmology.
