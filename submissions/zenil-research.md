# Zenil — research for the rebuild of the person page

Research note, 2026-12-23, for `docs/positioning/persons/z/zenil.md`. Living person: sourced statements only, neutrally put. Target: a short life, then ideas explained with his own examples and tied to works, with named critics; body 900–1,400 words.

**Marks:** **[C]** checked in an opened source, named; "via" means as that source gives it, the primary not opened. **[U]** unverified. **[S]** suggestion.

**Sources opened**
- **Z1** https://www.kcl.ac.uk/people/hector-zenil (the biography link). **Z2** His own site, https://hectorzenil.com/. **Z3** HAL record of the thesis, through the archive's search service.
- **Z4** Soler-Toscano and others 2014, arXiv:1211.1302. **Z5** Zenil and others 2018 (block decomposition), arXiv:1609.00110.
- **Z6** Zenil, "Algorithmic Information Dynamics", *Scholarpedia* (2020). **Z7** Zenil and others 2019, *iScience*, arXiv:1709.05429.
- **Z8** Gauvrit and others 2017, *PLOS Computational Biology*. **Z9** Hernández-Orozco, Kiani and Zenil 2018, arXiv:1709.00268.
- **Z10** Abrahão and others 2024. **Z11** Uthamacumaran and others 2024. **Z12** Kempes and others 2025. **Z13** Ozelim and others 2026, https://www.nature.com/articles/s44260-026-00088-w.
- **Z14** Vitányi 2020, arXiv:2002.07674. **Z15** Zenil 2020, "A Review of Methods for Estimating Algorithmic Complexity", arXiv:2003.11044.

---

## 1. Findings status

All are open on the page.

| Finding | Resolved here |
|---|---|
| The 2025 reply claims more than the page gives: a different complexity class (queue l.270) | §3 no. 7 |
| The 2018 *Royal Society Open Science* paper missing (queue l.270) | §3 no. 6 |
| "Allen Uthamacumaran" (queue l.319, l.546) | **Abicumaran** [C, Z11]; also wrong on the AIT debate page l.20 |
| Thesis behind a bot check | Title, author, Lille 1, supervisor Jean-Paul Delahaye, defended 21 June 2011 [C, Z3]; text not read |
| Life of three paragraphs of offices (N34, N42) | §2 |
| The critique stated as fact; praise; overlap with two other pages (N36) | §3 no. 7: a summary in "they argue" form, pointer to the debate page |
| No critic of his own methods (N38) | §4: Vitányi |

**Also wrong or missing.**
- **"A substantially larger chemical dataset" is not backed.** The 2024 paper re-analysed the assembly theorists' own data: 99 molecules, and 18 mass-spectrometry extracts, "on the same subset of molecules". [C, Z11]
- The defenders' reply is cut down to "physical grounding"; it is mainly mathematical, with counterexamples.
- The second PhD is in logic and epistemology, not "philosophy". [C, Z1]
- The exchange has moved on: a reply from his side in July 2026 (Z13).

## 2. Life

[C, Z1] unless marked. Keep to four or five lines.

- Two PhDs: computer science, Lille 1, 2011, under Jean-Paul Delahaye [C, Z3]; logic and epistemology, Paris 1 and the École normale supérieure.
- Postdoctoral work at Sheffield; then led the Algorithmic Dynamics Lab at the Karolinska Institute, Stockholm; senior researcher at Oxford, then Cambridge; adviser at the Alan Turing Institute.
- King's College London, from March 2024 [C, ORCID record]; co-leads the Algorithmic Dynamics Lab across both institutions. Founder of the spin-out company Algocyte.
- Born 1979, Mexico City; BSc at UNAM: **[U]**, in no source opened. The title's "(1979–)" needs a source or should go.

## 3. Key ideas

**1. The problem: how simple is a short string?** The algorithmic (Kolmogorov) complexity of an object is the length of the shortest program that produces it. No method can compute it in general.
- *His example.* Take the digits 1234567… in order. Statistics finds no repeats and calls it as disordered as can be. A tiny program makes it: keep adding one. [C, Z6] The digits of π are the same kind of case.
- The usual stand-in is a compression program such as zip. Two weaknesses, he argues: such programs catch "statistical regularities and not … algorithmic ones" [C, Z5], and they fail on short strings, because the compressed file must also carry instructions for unpacking. [C, Z4]

**2. The Coding Theorem Method (with Jean-Paul Delahaye from 2007; 2014).** *Explain in steps.*
- Turn the question round. Do not look for the shortest program for a given string; run every small program there is and count what comes out.
- What many programs produce is simple; what hardly any produce is complex. The link between the two is a theorem of Leonid Levin: "if a string has many long descriptions it also has a short one". "It beautifully connects frequency to complexity." [C, Z4]
- Done for all Turing machines with five states and two symbols, some 25 million million: this gives values for every string shorter than 12 bits and most up to 16. Known limits on how long such small machines can run before halting (the Busy Beaver numbers) say when to stop waiting. [C, Z4]

**3. The Block Decomposition Method (2018).** Larger objects are cut into small blocks. Look up each block in the table from no. 2 and add the values; a block that repeats costs little extra, only the count. At its best the sum approaches algorithmic complexity; at its worst it "behaves like entropy". [C, Z5] *Example:* 001101011010 looks random to entropy and to compression, yet many small machines print it, so the method scores it as simple. [C, Z5]

**4. Used on people: making things up at random (2017).** More than 3,400 people aged 4 to 91 were asked to invent a row of coin tosses that would look random to someone else, and similar tasks with cards and dice. Scored by the method, the ability peaks at 25 and falls from about 60. [C, Z8] *The most readable application; short strings are just what the older tools cannot score.*

**5. Algorithmic information dynamics: poke it and see (2019; book 2023, with Narsis Kiani and Jesper Tegnér).**
- A barometer falls before a storm but does not cause it; correlation cannot tell the two apart. [C, Z6]
- His proposal: describe the system by small programs that could generate it. Then remove one piece, say one link in a network, and ask whether the shortest description gets longer or shorter. A piece whose removal changes it much belongs to the mechanism; one whose removal hardly matters looks like noise. [C, Z6, Z7; the last clause is S, plain paraphrase]
- The authors applied it to the gene network of the bacterium *E. coli*, and report that the two kinds of element go with different biological roles. [C, Z6]

**6. Mutation in the space of programs (2018, with Santiago Hernández-Orozco and Kiani).** Following Gregory Chaitin's idea of evolution as a walk among programs. If mutations are drawn not evenly but with a bias to what short programs produce, simulated evolution of small black-and-white grids runs faster towards structured targets, and useful structures persist. The authors suggest this may bear on bursts of diversity and mass extinctions. [C, Z9] The largest grid was 16 by 16 and the biological examples small; the step to natural history is their suggestion. They say themselves that it fails where the target is random. [C, Z9]

**7. The argument about assembly theory.** *Two or three sentences and the pointer; the [debate page](/positioning/subjects/a/assembly-theory/the-algorithmic-information-theory-debate/) carries the rest.*
- **They argue** that the assembly index, the least number of joining steps that builds an object when parts can be reused, is a compression measure already known: it equals the size of a compressing grammar of the Lempel–Ziv kind, and so adds nothing to the explanation of selection. [C, Z10] On the original 99 molecules, standard measures track the index closely (correlations of about 0.87–0.88). [C, Z11]
- **Christopher Kempes and others (2025) answer** that the index is not the same: strings with equal length, letters and entropy can have different indices; exact computation is NP-complete, so a different class of problem from those compressors; and "approximating K is not, and was never, the goal of AT". Its meaning comes from being measured on molecules. [C, Z12]
- **His side, July 2026:** the example is too short and special; on longer and more varied strings the index follows compression and entropy. The claim is about method: if it behaves as a compression measure does, more evidence is needed that it "captures a distinct causal process". [C, Z13]

## 4. Critics and replies

**Paul Vitányi, "How incomputable is Kolmogorov complexity?" (2020).** The one critic to use; co-author of the standard textbook. [C, Z14; the textbook is S, on `kolmogorov.md`]
- *The objection.* Levin's theorem holds only up to a fixed constant, and that constant may be large, "much larger than, say, 100 bits". For strings of a dozen bits the values are "likely swamped by the constant hidden in the O(1) term". The approach "is problematic in the sense that it is only suggestive and can not be proved correct. Nonetheless, some applications make use of it."
- *Zenil's reply (2020).* The constant troubles every method, "not one exclusive to CTM", compression included; the method was "first and foremost designed to cover the regime of short strings, as no other method was available"; changing the machine model leaves the order of the strings much the same, and results can be tested. "When moving from theory to practice, one has to compromise on aspects of a theory that are not feasible." [C, Z15]
- *What it shows.* Whether a number for the simplicity of a very short string means anything apart from the language chosen. [S]

Kempes and others stand in §3 no. 7.

## 5. What other pages attribute to him

- `subjects/a/assembly-theory/the-algorithmic-information-theory-debate.md`: "Allen" (l.20) is wrong; "substantially larger chemical dataset" is not backed by the 2024 paper; "Earlier work appeared in *Parallel Processing Letters*" could not be identified. The page stops before the 2026 paper.
- `subjects/a/assembly-theory/index.md` l.26 and `other-reception.md` l.58: fit; the 2025 paper is no longer the last word.
- `persons/w/walker.md` l.38, `persons/k/kolmogorov.md` l.46, `persons/index.md` l.525: backed.

## 6. References, ready to paste

Keep all seven on the page as they stand. New (DOIs confirmed at Crossref unless marked):

- <span id="gauvrit-2017"></span>**Gauvrit, Nicolas**, Hector Zenil, Fernando Soler-Toscano, Jean-Paul Delahaye and Peter Brugger (2017). [Human behavioral complexity peaks at age 25](https://doi.org/10.1371/journal.pcbi.1005408). *PLOS Computational Biology* 13(4): e1005408.
- <span id="hernandez-orozco-2018"></span>**Hernández-Orozco, Santiago**, Narsis A. Kiani and Hector Zenil (2018). [Algorithmically probable mutations reproduce aspects of evolution, such as convergence rate, genetic memory and modularity](https://doi.org/10.1098/rsos.180399). *Royal Society Open Science* 5(8): 180399.
- <span id="ozelim-2026"></span>**Ozelim, Luan**, Abicumaran Uthamacumaran, Felipe S. Abrahão, Santiago Hernández-Orozco, Narsis A. Kiani, Jesper Tegnér, Francisco Hernández-Quiroz and Hector Zenil (2026). [Assembly theory collapses to dictionary compression and is rendered redundant by common statistical algorithms](https://doi.org/10.1038/s44260-026-00088-w). *npj Complexity* 3: 37.
- <span id="vitanyi-2020"></span>**[Vitányi, Paul](https://en.wikipedia.org/wiki/Paul_Vit%C3%A1nyi)** (2020). [How incomputable is Kolmogorov complexity?](https://doi.org/10.3390/e22040408) *Entropy* 22(4): 408.
- <span id="zenil-2019"></span>**Zenil, Hector**, Narsis A. Kiani and others (2019). [An algorithmic information calculus for causal discovery and reprogramming systems](https://doi.org/10.1016/j.isci.2019.07.043). *iScience* 19: 1160–1172.
- <span id="zenil-2020"></span>**Zenil, Hector** (2020). [A review of methods for estimating algorithmic complexity: options, challenges, and new directions](https://doi.org/10.3390/e22060612). *Entropy* 22(6): 612.
- <span id="zenil-2020b"></span>**Zenil, Hector** (2020). [Algorithmic information dynamics](http://www.scholarpedia.org/article/Algorithmic_Information_Dynamics). *Scholarpedia* 15(7): 53143.

## 7. Open checks and blocked sources

- **[U]:** birth year and place, UNAM, the MPhil.
- **Blocked:** the thesis text (bot check); the Online Algorithmic Complexity Calculator, complexity-calculator.com (406); the *Royal Society Open Science* page (403; preprint read instead). Wikipedia has no article on him in English or French.
- Results in nos. 4–6 are the authors' own; no independent test was looked for.

## 8. Placement and discard

**Options [S].** (a) Lead with the counting string, then the three methods, then the coin tosses, networks and mutation, Vitányi, and assembly theory last in one short paragraph. (b) The same without no. 6, if space is short. See also: Kolmogorov, and the AIT debate page.

**Discard:** citizenship, awards, fellowships and the list of offices; "cherry-picked", "failed to cite" and similar charges from either side; the page's "Framing" level (attribution quarrel); the company beyond its name.
