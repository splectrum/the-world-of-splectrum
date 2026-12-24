# Zenil — checked material for the rework

2026-12-24. A living person: sourced statements only. Checked at the source named unless marked UNCHECKED. **C14** = `soler-toscano-2014`; **B18** = `zenil-2018`; **S20** = Scholarpedia 2020; **A24** = `abrahao-2024`; **V** = `vitanyi-2020`. Preprints were read for C14, B18 and V. Older findings: `git show f8b77218:submissions/zenil-research.md`.

## Inbound: what linking pages rely on

- `kolmogorov`: "what was built on the measure is told under … Zenil". **Told, not findable by name.**
- `cronin`: programs that make files smaller also look for what is repeated, so the assembly index is nothing new. **Held.**
- `walker`: the index is a known measure of how far a description can be compressed. **Held.**
- AIT debate page: equivalence with LZ compression; an approximation to algorithmic complexity; the size of a compressing grammar; Shannon entropy does as well. **Only "a program that makes files smaller" is held; the names are missing.** The replies are told there in full.
- `wolfram`: only a "See also". **No reason given on the page.** One clause would do: he edited *Irreducibility and Computational Equivalence: 10 Years After Wolfram's "A New Kind of Science"* (Springer, 2013; library record, IdRef).
- persons index: "computer scientist, complexity researcher". **The opening does not say it.**

## Names to restore

- **Algorithmic information theory.** The study of information by the length of programs. **Kolmogorov complexity**, or *algorithmic complexity*: the length of the shortest program that outputs an object. It cannot be computed in general, only approached from above (B18 §1.1).
- **Shannon entropy and lossless compression.** *Lempel–Ziv* (LZ) programs find repeated pieces and approach entropy, not algorithmic complexity (B18 §2). So 1234567… looks random to them. This is his objection to the usual practice.
- **Coding Theorem Method** (CTM). Run all small Turing machines and count what comes out; what comes out often is simple. It rests on the *coding theorem* of Levin (1974), which ties **algorithmic probability** (Solomonoff, Levin) to complexity. First carried out with Delahaye for machines with up to four states (2012); C14 has five states.
- **Block Decomposition Method** (BDM, 2018). Cut a large object into blocks, look up each in the CTM table, add. Repeated blocks cost little. Where it loses accuracy it "performs like Shannon entropy" (B18, abstract).
- **Algorithmic information dynamics** (AID). A framework for *causal discovery*: disturb a system, for example by removing one link, and see how the estimated algorithmic complexity changes (S20). S20 presents it as an alternative or a complement to Judea Pearl's *do-calculus*; that is the authors' own claim. King's College says that he "introduced the field". Paper of 2019, book of 2023, both with Kiani and Tegnér.
- **Algorithmic mutation** (2018). Changes drawn by algorithmic probability instead of evenly. It follows Gregory Chaitin's *metabiology*.
- **The LZ claim about assembly theory** (A24). They "prove the equivalence between Assembly Theory (AT) and Shannon Entropy via a method" of the LZ family; the index is "equivalent to the size" of a compressing grammar. Kempes and others deny the equivalence (2025). Always write "they argue": King's College's page has "disprove", which is one side's word.

## Critics: targets

- Vitányi (2020) names C14 and the thesis of 2011. The constant in the coding theorem is "much larger than, say, 100 bits", and the results are "likely swamped" by it. The method "is only suggestive and can not be proved correct. Nonetheless, some applications make use of it."
- Reply (`zenil-2020`): every method has a constant; other machines give much the same order.

## Present page

- **Title and H1: "(1979–)" is contradicted.** The authority record of the French university libraries gives **1977** ([IdRef](https://www.idref.fr/15205149X)); so does Wikidata, which may depend on it. No source for 1979 was found. The persons index gives no year. Either 1977 or no year.
- The second doctorate: Paris 1, 2015 (IdRef).
- The Karolinska laboratory: he still co-leads it, now jointly with King's (King's page).
- Summary: "a *weak version* of algorithmic complexity" is the wording of the first preprint. The published title has "an approximation to algorithmic complexity based on LZ compression". Use the published wording.
- "Take one piece away": the direction (longer or shorter) is right (preprint of 2019).

## References to add

- <span id="delahaye-2012"></span>**[Delahaye, Jean-Paul](https://en.wikipedia.org/wiki/Jean-Paul_Delahaye)** and Hector Zenil (2012). [Numerical evaluation of algorithmic complexity for short strings: a glance into the innermost structure of randomness](https://doi.org/10.1016/j.amc.2011.10.006). *Applied Mathematics and Computation* 219(1): 63–77. (Abstract read at arXiv:1101.4795.)
- <span id="zenil-2020b"></span>**Zenil, Hector**, Narsis A. Kiani, Felipe S. Abrahão and Jesper Tegnér (2020). [Algorithmic information dynamics](http://www.scholarpedia.org/article/Algorithmic_Information_Dynamics). *Scholarpedia* 15(7): 53143.
- `solomonoff-1964`: `persons/k/kolmogorov.md`. Levin 1974 is cited through B18; not opened.

## Linking pages

- No error found. `cronin`, `walker`, `kolmogorov` and the debate page agree with the sources.
- No post, seed or ring page links here.
