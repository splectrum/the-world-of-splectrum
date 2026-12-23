# Entropy: research for the rebuild of the subject page

Research note, 2026-12-23, for `docs/positioning/subjects/e/entropy/index.md` (EN). Target 900–1,600 words.

**Marks:** **[C]** checked in an opened source, named. **[U]** not verified. **[S]** suggestion. "Page" = the current page; "l." = its line.

**Sources opened**
- **FW** Frigg and Werndl, "Entropy: a guide for the perplexed", preprint of June 2010, [LSE Research Online](https://researchonline.lse.ac.uk/id/eprint/31112). Page numbers are the preprint's.
- **SM** SEP, "Philosophy of statistical mechanics" (Frigg and Werndl 2023). **BH** Bekenstein, "Bekenstein-Hawking entropy", Scholarpedia (2008). **TE** "Topological entropy", Scholarpedia (2008).
- **GV** Grünwald and Vitányi, arXiv cs/0410002. **HT** Hanel and Thurner, arXiv 1005.0138. **L** Leinster, *Entropy and Diversity*, arXiv 2012.02113. **P** Petz, arXiv math-ph/0102013. **V** Vedral, arXiv quant-ph/0102094. **S48** Shannon 1948.
- **CF** Conceição and Ferreira, [UTIP working paper 14](https://utip.lbj.utexas.edu/papers/utip_14.pdf).
- Abstracts only where marked.

---

## 1. The most serious error

L.31 says Frigg and Werndl judge "the dynamical-systems entropies formally but not materially analogous to the information-theoretic ones". **Wrong [C].** What they call only formally analogous is the **topological entropy and the Kolmogorov–Sinai entropy, to each other**: "all we have is a formal analogy between the KS-entropy and the topological entropy" (FW §5, pp. 24–26). The KS entropy they do tie to Shannon: "the only link of the KS-entropy to entropy notions is with the Shannon entropy". L.59, the closing paragraph, rests on the same misreading. Cut it whole.

## 2. Findings

| Finding | State and mend |
|---|---|
| N13, verdict wording | Right. Go: "The distinction does real work", "genuinely connected rather than merely named alike", "tightest link in the family", "deepest connection", "popular accounts tend to drop" |
| N13, critics without names | Right. Names in §5. Margalef 1957: not verified; drop |
| N13, l.55 last sentence (ageing and the second law) | The page's own argument, no source. Cut |
| N23, l.17, about itself; N32, methylation twice | Right. Drop the first; methylation once (§5) |
| N29, three homes; 2d-5 N3, who said what | Right. §4; §3 |
| 2d-5 N4, pointers | Maximum entropy to `/positioning/subjects/t/thermodynamics/what-entropy-is/`; black holes to `/positioning/subjects/t/thermodynamics/black-holes/`. The quantum sentence on this page also explains "entanglement entropy" and "negative conditional entropy", which the bundle uses unexplained |
| 2d-5 N28, one home for the anecdote | This page. The Shannon page and information-and-computation then point here |
| Queue l.484 | Kolmogorov's compound terms stay unlinked |

## 3. The von Neumann story

What the 1982 interview holds, from the repo's own check of 2026-09-20 at the transcript (`git show 24647c22:submissions/entropy-source-check.md`). I could not reopen the transcript (blocked, §9). **[C via that check]**

- It is **Robert Price, the interviewer**, who says the 1945 cryptography report already used the word, and who believes Shannon was not in touch with von Neumann at the time. Shannon confirms neither.
- Shannon does not think von Neumann told him so. A physicist, name forgotten, once asked him about the story. **Price suggests Jaynes**; Shannon assents loosely. A guess, not an identification.

So on our pages:
- **information-and-computation l.22** ("Shannon later denied, pointing out that he had used the word in a classified report in 1945") names the wrong speaker.
- **Shannon page l.38**, "Shannon denied it… observing that…", makes Shannon the one who observes. It was Price.
- **This page**: "whom Price identified as Jaynes" says too much; "circulated back to its own supposed source" is the page's reading. Cut both.

The exact wording of the denial is [U] (two versions are in circulation), and the archive asks written permission before the interview is quoted. **[S]** Paraphrase, and quote only Tribus and McIrvine. Their line, as quoted in P p. 6: "nobody knows what entropy really is, so in a debate you will always have the advantage" [C].

"Has no comparable record" (l.27) is wrong. Shannon gave a printed ground: "The form of H will be recognized as that of entropy as defined in certain formulations of statistical mechanics", and he names "the H in Boltzmann's famous H theorem" (S48 §6) [C].

**Clausius:** the quotation is W. F. Magie's translation (*A Source Book in Physics*, 1935). Name the translator.

## 4. The three missing homes

**Quantum.** Von Neumann, 1927. Take it from the von Neumann page: gas in a box, and walls that let one kind through; "If one knows the state exactly, the entropy is nought. The more mixed the state is, the larger it is." (Petz says he never linked it to information. The person page says he later did; follow it.) When two particles are entangled, the whole can be known exactly while each part alone is mixed. The von Neumann entropy of one part then measures how entangled they are (V) [C].

**Black holes.** The entropy is a quarter of the area of the horizon, in Planck units. A hole of one solar mass has about 4×10^77, "about twenty orders of magnitude larger than the thermodynamic entropy of the sun" (BH) [C]. Whether this is thermodynamics at all: pointer to the black-holes page.

**Maximum entropy.** Jaynes 1957: if you know only a few averages, assume the distribution with the highest entropy that fits them, "the least committal" one (SM §6.6) [C]. On this approach statistical mechanics "is about our knowledge of the world and not about the world itself". "To date, there is no consensus on its significance, or even cogency" (SM §6.6) [C]; the critics are on what-entropy-is.

## 5. The other claims

**One idea or many**
- FW p. 30: all notions they discuss, "except the thermodynamic and the topological entropy, can be understood as variants of some information theoretic notion of entropy. However, this should not distract from the fact that different notions of entropy have different meanings and play different roles" [C]. For want of space they leave out quantum mechanics and cosmology (§1): say so.
- FW §2: thermodynamic entropy "has no intuitive interpretation as a measure of disorder" [C].
- Formal and material analogy: from Mary Hesse, 1963 (FW p. 25) [C].
- Axioms (HT) [C]: continuity; largest when all outcomes are equal; adding an impossible outcome changes nothing; and a rule for composite systems. All four give Shannon's form. Drop the fourth and other entropies fit, Tsallis's among them. "Very little else satisfies the constraints" becomes "nothing else, up to a constant".
- L.33: Feldman and Crutchfield write about measures of **complexity**, not entropy [C abstracts]. Drop the exchange, with Davison and Shiner **[S]**.

**Messages**
- FW §3: a message is informative not through "its meaning but the fact that it has been selected from a set of possible messages" [C]. A fair coin gives one bit; a coin that always falls heads, none **[S]**.
- Rényi 1961 drops one of Shannon's conditions; Shannon's is the limit at *q* = 1 (FW) [C].
- Relative and cross entropy: [U]. One plain sentence at most.
- Tsallis 1988. **Critics:** Nauenberg 2003, temperature and heat exchange cannot be defined between systems of different *q*; Pressé, Ghosh, Lee and Dill 2013, such entropies bring in biases "not warranted by the data" [C abstracts]. **For:** HT 2011, where strongly interacting systems break the fourth axiom, other entropies follow [C]. The page's "whichever distribution is wanted" has no source: replace.

**Single strings.** A thousand zeros has a short recipe; a thousand coin tosses, as a rule, has none **[S]**. On average over a source, Kolmogorov complexity and Shannon entropy agree to within a constant that depends on how complicated the source is; for complicated ones "these two quantities may be wide apart" (GV §2.3) [C]. L.39 is right.

**Motion**
- KS entropy: how much new information each next look at a moving system brings, given all past looks (FW §5) [C]. That some deterministic systems have any was a "big surprise" (FW) [C]. L.41 "for the isomorphism problem rather than for chaos" is one-sided: both motives are there (FW fn 32; Sinai on the Kolmogorov page).
- Ornstein 1970: two Bernoulli shifts (endless coin or dice throwing) with the same entropy are the same system in another dress [C].
- Topological entropy (Adler, Konheim and McAndrew 1965): roughly how fast the number of distinguishable paths grows; no probabilities. It is the upper bound of the KS entropies (TE; FW eq. 42) [C].
- Thermodynamic formalism, l.43: [U]. Cut.

**Species.** Use Jost's two examples (L, Ex. 2.4.7 and 2.4.11, adapted from Jost) [C]:
- A plague kills nine in ten of a million equally common species. The Shannon index falls by only about 17%.
- An oil company destroys half of sixteen islands with no species in common. Each side can claim 83%: 83% of diversity kept, or 83% lost. Counted in effective species it is half.

Jost 2006: indices of this kind "are not themselves diversities"; convert them to an effective number of species [C]. Leinster writes that the principle "appears to be gaining acceptance" [C], so "Ecology adopted the conversion" is too strong. **Against the whole apparatus:** Hurlbert 1971, diversity "has become a meaningless concept" [C abstract]. "His rarefaction survived" [U], drop.

**Genes.** Sequence logos: the height of a stack of letters shows the information at that place, in bits [C abstract]; "substitution tolerance" [U]. Methylation: clocks built on its entropy "predict chronological age with similar accuracy as common approaches" (Chan, Rubbi and Pellegrini 2025) [C abstract]; "out of sample" [U].

**Ageing.** Yang et al. 2023: loss of epigenetic information is a cause of ageing, and a reversible one [C abstract]. **Against:** Timmons and Brenner 2024 (title [C]; the cytotoxicity argument [U]). **The reply is missing on the page:** Yang, Hayano, Rajman and Sinclair 2024 (existence [C], argument [U]).

**Incomes.** Theil 1967 built his index on information theory: the largest possible entropy minus the actual one [C]. Only "entropy based" measures split perfectly into inequality within and between groups (CF, after Shorrocks 1980); the Gini does not [C].

**Material.** Georgescu-Roegen 1971: a "fourth law", complete recycling is impossible. **Against:** Ayres 1999, with enough energy even waste heaps can be mined again (entry [C]; argument [C] via Wikipedia, "Nicholas Georgescu-Roegen"). So not "rejected by the field he founded".

**Networks** (l.57). The variants and "firmer ground" are [U]: cut the paragraph. If kept, name the critics: Zenil, Kiani and Tegnér 2017 (10.1103/PhysRevE.96.012308), one graph described in two complete ways gets different entropies [C].

## 6. Reliance

No page links to an anchor here. Pages that count on content:
- **ct/probability-and-entropy** l.42; **what-entropy-is** l.14, "one concept or a family"; **information-and-computation** l.22, l.77
- **language/information** l.14: Shannon's measure. **Kolmogorov** l.38: the KS entropy. **Shannon** l.28, **Gibbs** l.26
- Post 2026-10-24 (report only)

## 7. References

Keep: clausius-1865, frigg-2011, georgescu-roegen-1971, hurlbert-1971, jost-2006, ornstein-1970, schneider-1990, shannon-1948, timmons-2024, tribus-1971, yang-2023.

Copy exactly: `von-neumann-1927` (von Neumann page), `jaynes-1957` and `frigg-2023` (what-entropy-is), `kolmogorov-1958` (Kolmogorov page).

New (titles checked at Crossref):
- <span id="ayres-1999"></span>**Ayres, Robert U.** (1999). [The second law, the fourth law, recycling and limits to growth](https://doi.org/10.1016/S0921-8009(98)00098-6). *Ecological Economics* 29(3): 473–483.
- <span id="bekenstein-2008"></span>**Bekenstein, Jacob D.** (2008). [Bekenstein-Hawking entropy](https://doi.org/10.4249/scholarpedia.7375). *Scholarpedia* 3(10): 7375.
- <span id="chan-2025"></span>**Chan, Jonathan**, Liudmilla Rubbi and Matteo Pellegrini (2025). [DNA methylation entropy is a biomarker for aging](https://doi.org/10.18632/aging.206220). *Aging* 17(3): 685–698. 
- <span id="grunwald-2004"></span>**Grünwald, Peter** and Paul Vitányi (2004). [Shannon information and Kolmogorov complexity](https://arxiv.org/abs/cs/0410002). arXiv.
- <span id="hanel-2011"></span>**Hanel, Rudolf** and Stefan Thurner (2011). [A comprehensive classification of complex statistical systems and an axiomatic derivation of their entropy and distribution functions](https://doi.org/10.1209/0295-5075/93/20006). *Europhysics Letters* 93(2): 20006.
- <span id="leinster-2021"></span>**Leinster, Tom** (2021). [*Entropy and Diversity: The Axiomatic Approach*](https://doi.org/10.1017/9781108963558). Cambridge: Cambridge University Press.
- <span id="nauenberg-2003"></span>**Nauenberg, Michael** (2003). [Critique of *q*-entropy for thermal statistics](https://doi.org/10.1103/PhysRevE.67.036114). *Physical Review E* 67: 036114.
- <span id="presse-2013"></span>**Pressé, Steve**, Kingshuk Ghosh, Julian Lee and Ken A. Dill (2013). [Nonadditive entropies yield probability distributions with biases not warranted by the data](https://doi.org/10.1103/PhysRevLett.111.180604). *Physical Review Letters* 111: 180604.
- <span id="tsallis-1988"></span>**Tsallis, Constantino** (1988). [Possible generalization of Boltzmann-Gibbs statistics](https://doi.org/10.1007/BF01016429). *Journal of Statistical Physics* 52(1–2): 479–487.
- <span id="vedral-2002"></span>**Vedral, Vlatko** (2002). [The role of relative entropy in quantum information theory](https://doi.org/10.1103/RevModPhys.74.197). *Reviews of Modern Physics* 74: 197–234.
- <span id="yang-2024"></span>**Yang, Jae-Hyun**, Motoshi Hayano, Luis A. Rajman and David A. Sinclair (2024). [Response to: The information theory of aging has not been tested](https://doi.org/10.1016/j.cell.2024.01.014). *Cell* 187(5): 1103–1105.

## 8. Outline [S]

1. **Where does the word come from?** Clausius; Shannon's printed ground; the anecdote in three sentences.
2. **What is it in physics?** Heat, counting, ensembles in one paragraph with the pointer; then quantum; then black holes.
3. **How much does a message tell you?** Coin, bit, Shannon; Rényi in a line; single strings.
4. **What should you assume when you know little?** Jaynes; pointer.
5. **How much news does a moving system bring?** Kolmogorov–Sinai, Ornstein, topological.
6. **How many species, how unequal the incomes?** Plague and islands; Hurlbert; logos and methylation; Theil; Georgescu-Roegen and Ayres.
7. **One idea or many?** Frigg and Werndl with Hesse; the axioms; Tsallis and critics; ageing, with the reply.

**Keep word for word:** the Clausius quotation; the first two sentences of l.31 on Hesse; the summary.

**Set aside for Jules:** quote or paraphrase the 1982 interview; l.59's lesson about shared names (no author found for it).

## 9. Blocked and open

Blocked: ethw.org (Price interview; bot check), philsci-archive, core.ac.uk, philarchive, loujost.com, aging-us.com. The 1984 print of the interview (*IEEE Communications Magazine* 22(5)) was not opened.
