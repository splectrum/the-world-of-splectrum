# Zermelo — research for the rebuild of the person page

Research note, 2026-12-23, for `docs/positioning/persons/z/zermelo.md`. Target: 900–1,400 words.

**Marks:** **[C]** checked in an opened source, named; "via" = quoted as given there, primary not opened. **[U]** unverified. **[S]** suggestion. English of the 1896 papers mine.

**Sources opened**
- **Z1** Zermelo 1896a and **Z2** 1896b, *Annalen* scans (archive.org, `sim_annalen-der-physik_1896_57_3` and `_59_4`). **Z3** Boltzmann's reply, 1896 (`_57_4`).
- **Z4** SEP: Hallett, "Zermelo's axiomatization of set theory". **Z5** SEP: Bell, "The axiom of choice". **Z6** SEP: "The early development of set theory". **Z7** SEP: Uffink, "Boltzmann's work in statistical physics".
- **Z8** Schwalbe and Walker, discussion-paper version, with their translation of the chess paper. **Z9** Russell 1919, scan.
- **Z10** MacTutor; *Dictionary of Scientific Biography* (van Rootselaar, at encyclopedia.com).

---

## 1. Findings status

| Finding | State |
|---|---|
| His own conclusion and rejoinder missing; section ends on Boltzmann (N1, closers 9) | §3 no. 1–2 |
| 10^(10^19) years without a work | Already replaced; new wording right: Z3 p. 783, "viele Trillionen Stellen" (German Trillion: 10^18) |
| Post with Planck missing | §2 |
| "Privatdozent at Göttingen (1897–1910)" | Wrong: there from 1897, Privatdozent 1899, titular professor 1905 |
| "The proof required a new axiom" (1904) | Imprecise: a "logical principle" in 1904, an axiom in 1908: §3 no. 3 |
| Critics of 1904 without works | §4 |
| "equally consequential"; "first sustained foundational debate" | Verdicts; cut |
| "proved by Gödel in 1938 and Cohen in 1963" | Two halves: §3 no. 3 |
| Salute story | One clause: §2 |
| Chess theorem (1913) missing | §3 no. 5 |

## 2. Life

- Born in Berlin, 27 July 1871. Studied mathematics, physics and philosophy in Berlin, Halle and Freiburg; doctorate Berlin, 1894. [C, Z10]
- Assistant to Max Planck in Berlin, where he wrote the recurrence papers. [C, Z7, Z10]
- Göttingen from 1897; Privatdozent 1899; titular professor 1905. [C, Z10]
- Professor in Zurich, 1910–16; resigned for poor health. Honorary professor in Freiburg from 1926; gave it up in 1935 in disapproval of the Hitler regime; reinstated 1946. Died in Freiburg, 21 May 1953. [C, Z10]

External link: https://mathshistory.st-andrews.ac.uk/Biographies/Zermelo/

## 3. Key ideas

**1. What has happened must come round again (1896).** Henri Poincaré had proved in 1890 that a closed mechanical system returns, not exactly but as nearly as you like, to a state it was once in, and does so again and again. Zermelo saw that this holds for the molecules of a gas. [C, Z1, p. 485]
- *His picture:* think of all states of the system as points in a steadily flowing liquid that cannot be squeezed, in a closed vessel. Follow one thread of the flow. The liquid can neither break out nor pile up, so the thread must come back to where it began. [C, Z1, p. 489, for three variables]
- *What follows:* the second law says entropy only grows. But whatever grows on the way out must shrink on the way back. So no quantity fixed by the mechanical state can always grow. [C, Z1]
- *A way out he closes:* one could say that only the rare starting states that never return occur in nature. Irrefutable, he says, but without parallel in physics. [C, Z1, p. 492]
- *His conclusion:* either the second law or the mechanical picture of nature must be given "eine principiell andere Fassung", a form different in principle. [C, Z1, p. 493] Uffink: the paper "is by no means hostile. It presents a careful logical argument that leads him to a dilemma". [C, Z7]

**2. The loaded dice (the rejoinder, 1896).** Boltzmann replied that the law is only one of probability and the return far too distant to be seen: Zermelo is like a player who thinks his dice are loaded because he has never thrown a thousand ones in a row. [C, Z3, pp. 773, 778–779] Zermelo grants that the return is too far off to watch. [C, Z2, p. 794] His question is why we always see entropy grow and never by itself the reverse. [C, Z2, p. 795]
- *Probability has no arrow.* The idea of probability "gar nichts Zeitliches enthält", contains nothing about time. The same argument works with beginning and end exchanged. [C, Z2, p. 799]
- *The start is put in.* A curve that wanders up and down has as many rises as falls. To have it fall from where we begin, we must suppose a peak there: "man müsste eben das voraussetzen, was man beweisen will", one would have to assume what one wants to prove. [C, Z2, p. 799]
- *His own dice.* Dice from a certain maker always show the one too often when new: 200 times in the first 600 throws instead of 100, then less, then the normal number. One player finds this in order: the laws of chance show only in the long run. The other says the dice were loaded and wear has made them fair. "Dieser letzteren Meinung wäre ich nun auch": that would be my opinion too. [C, Z2, pp. 799–800] A steady change in one direction asks for a cause. [S, gloss]
- What it shows: [The laws and the reduction](/positioning/subjects/t/thermodynamics/the-laws-and-the-reduction/).

**3. Choosing without a rule (1904, 1908).** A collection is *well-ordered* if every part of it has a first member. The counting numbers are; with the negative numbers added they are not: there is no first. [C, Z10] Zermelo proved that every collection can be put in such an order.
- *How:* suppose each part has one "distinguished" member. Take that of the whole, then that of what is left, and so on. [C, Z4, 1904: 516] Everything hangs on picking all those members with no rule for picking.
- In 1904 he calls this a "logical principle" that "cannot, to be sure, be reduced to a still simpler one, but it is applied without hesitation everywhere in mathematical deduction". [C, via Z4, p. 516] In 1908 it is an axiom: a set split into separate non-empty parts has a subset with exactly one member from each. [C, via Z4, 1908a: 110, paraphrased]
- *Bertrand Russell's illustration (1919), not his.* A millionaire buys a pair of socks whenever he buys a pair of boots, without end. "Among boots we can distinguish right and left, and therefore we can make a selection of one out of each pair"; "with socks no such principle of selection suggests itself". [C, Z9, p. 126]
- *After:* Gödel (1938): it adds no contradiction to the other axioms. Cohen (1963): it does not follow from them. [C, Z5] A strange result (Banach and Tarski, 1924): with it a solid ball can be cut into finitely many pieces that make two balls of the same size. [C, Z5] One sentence each; link *Gödel*, *Tarski*.

**4. A list of what sets there are (1908).** It had been assumed that any property collects its things into a set. That gives contradictions. Russell's: the set of all sets that are not members of themselves is a member of itself exactly if it is not. Zermelo found it too, independently. [C, Z6]
- *His aim:* to restrict the principles "sufficiently to exclude all contradictions" and keep them "sufficiently wide to retain all that is valuable in this theory". [C, via Z4, 1908b: 261] He gives seven axioms.
- *The key one, separation:* a property can only pick members out of a set already given. [C, Z4]
- *The paradox becomes a theorem:* from any set M pick out the members that are not members of themselves; that part cannot be a member of M. So no set contains everything, "and this disposes of the 'Russell antinomy' so far as we are concerned". [C, via Z4, p. 265]
- *What he leaves open:* "I have not yet even been able to prove rigorously that my axioms are 'consistent'". [C, via Z4, p. 262]
- *After:* extended by Fraenkel and Skolem (§4) it is the system ZF, with choice ZFC. [C, Z4]

**5. Chess (1913).** Can the value of a position be "determined or at least defined in a mathematically-objective manner, without having to make reference to more subjective-psychological notions such as the 'perfect player'"? Yes: in each position either White can force a win, or Black can, or each can at least force a draw. A forced win needs no more moves than there are positions, for otherwise one would recur and White could have played at once what he played the second time. Which case the opening is, he leaves open: were it answered, "chess would of course lose the character of a game at all". [C, via Z8] He does not reason backward from the end, as is often said. [C, Z8] Link *von Neumann*.

## 4. Critics and replies

- **Ludwig Boltzmann (1896), on recurrence**: §3 no. 2. End on Zermelo's rejoinder.
- **Émile Borel (1905), on choice.** Without a law by which the choices are made, nothing has been defined. *Reply (1908):* that no rule can be given is just why it is an axiom. More generally, to banish facts because certain principles cannot reach them "would be like forbidding the further extension of the theory of parallels in geometry because the axiom upon which this theory rests has been shown to be unprovable". [C, via Z4, 1908a: 115; Borel in paraphrase, Z4]
- **Henri Poincaré (1909), on the axioms.** Zermelo "has erected an enclosing wall which keeps out the intruders who could come from without. But he does not query whether there could be intruders from within". [C, via Z4, p. 477]
- **Abraham Fraenkel (1922) and Thoralf Skolem (1922).** What counts as a "definite" property is left vague, and some large sets cannot be reached. Skolem made the first precise; both added an axiom, replacement. Zermelo took over replacement in 1930, but not Skolem's limit on properties. [C, Z4]

## 5. What other pages attribute to him

*Backed:* `the-laws-and-the-reduction.md` l.38, `boltzmann.md` l.64, `persons/index.md` l.526, `poincare.md` l.20, `godel.md` l.30, `lawvere.md` l.24.
*Seed (report only):* `seed/the-arrow-of-time.md` l.22, backed.

## 6. References, ready to paste

Keep as on the page: `boltzmann-1896b`, `zermelo-1896`, `-1904`, `-1908a`, `-1908b`. Copy `poincare-1890` (`poincare.md`), `uffink-2024`, `godel-1938` and `cohen-1963` (`godel.md`), `banach-1924` (`tarski.md`), `russell-1919a` (`russell.md`), linking names where a page exists.

- <span id="borel-1905"></span>**[Borel, Émile](https://en.wikipedia.org/wiki/%C3%89mile_Borel)** (1905). [Quelques remarques sur les principes de la théorie des ensembles](https://doi.org/10.1007/BF01677266). *Mathematische Annalen* 60: 194–195.
- <span id="fraenkel-1922"></span>**[Fraenkel, Abraham](https://en.wikipedia.org/wiki/Abraham_Fraenkel)** (1922). [Zu den Grundlagen der Cantor-Zermeloschen Mengenlehre](https://doi.org/10.1007/BF01457986). *Mathematische Annalen* 86: 230–237.
- <span id="hallett-2013"></span>**Hallett, Michael** (2013). [Zermelo's axiomatization of set theory](https://plato.stanford.edu/entries/zermelo-set-theory/). *Stanford Encyclopedia of Philosophy*.
- <span id="poincare-1909"></span>**[Poincaré, Henri](/positioning/persons/p/poincare/)** (1909). La logique de l'infini. *Revue de métaphysique et de morale* 17: 461–482.
- <span id="schwalbe-2001"></span>**Schwalbe, Ulrich** and Paul Walker (2001). [Zermelo and the early history of game theory](https://doi.org/10.1006/game.2000.0794). *Games and Economic Behavior* 34(1): 123–137.
- <span id="skolem-1923"></span>**[Skolem, Thoralf](https://en.wikipedia.org/wiki/Thoralf_Skolem)** (1923). Einige Bemerkungen zur axiomatischen Begründung der Mengenlehre. *Den femte skandinaviska matematikerkongressen* (Helsinki, 1922): 217–232.
- <span id="zermelo-1896b"></span>**Zermelo, Ernst** (1896). [Ueber mechanische Erklärungen irreversibler Vorgänge](https://doi.org/10.1002/andp.18962951216). *Annalen der Physik* 59(4): 793–801.
- <span id="zermelo-1913"></span>**Zermelo, Ernst** (1913). [Über eine Anwendung der Mengenlehre auf die Theorie des Schachspiels](https://archive.org/details/proceedingsoffif0002ewho). In *Proceedings of the Fifth International Congress of Mathematicians*, vol. II: 501–504. Cambridge: Cambridge University Press.
- <span id="zermelo-1930"></span>**Zermelo, Ernst** (1930). [Über Grenzzahlen und Mengenbereiche](https://doi.org/10.4064/fm-16-1-29-47). *Fundamenta Mathematicae* 16: 29–47.

## 7. Open checks and blocked sources

- Set-theory papers of 1904–1930, Borel, Poincaré 1909, Fraenkel and Skolem read only via Z4. First page of Poincaré 1909: Z4 has 462, other listings 461 [U].
- Blocked: Freiburg university pages, Zenodo. *Collected Works* scan not used (copyright doubtful).

## 8. Placement and discard

**Options.** (a) Four parts: recurrence with the rejoinder, choice, the axioms, chess in brief. (b) Argument here; what it shows on *The laws and the reduction*. (c) See also: *Boltzmann*, *Gödel*, *von Neumann*.

**Discard.** The 1904 critics without works, the salute story, health and late years, who found the paradox first, what mathematicians accept today.
