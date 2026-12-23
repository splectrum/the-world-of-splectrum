# Lawvere — research for the rebuild of the person page

Research note, 2026-12-23, for `docs/positioning/persons/l/lawvere.md`. Target: a short life, then ideas reported and tied to works, with named critics; body 900–1,400 words.

**Marks:** **[C]** checked against a source that was opened, named with the claim; "via" means quoted as that source gives it. **[U]** unverified. **[S]** suggestion.

**Sources opened** (TAC = open reprints at http://www.tac.mta.ca/tac/reprints/, exact files in §6)
- **L1** the 1963 thesis, TAC 5. **L2** the 1964 paper, long version, TAC 11, with McLarty's introduction. **L3** "Adjointness in Foundations", TAC 16. **L4** "Diagonal Arguments", TAC 15. **L5** "Quantifiers and Sheaves", congress volume. **L6** "Metric Spaces", TAC 1. **L7** "Taking Categories Seriously", TAC 8. **L8** the 1962 paper.
- **L9** Interview by Clementino and Picado (2007), http://www.mat.uc.pt/~picado/lawvere/interview.pdf.
- **L10** Anders Kock, obituary (2023), https://tildeweb.au.dk/au76680/MAG-143.pdf. **L11** *Buffalo News* obituary, https://lawverearchives.com/wp-content/uploads/2025/01/Buffalo-News-obituary-of-FWL.pdf.
- **L12** Tom Leinster, "Rethinking set theory", https://arxiv.org/abs/1212.6543. **L13** Fong and Spivak, *Seven Sketches in Compositionality*, https://arxiv.org/abs/1803.05316. **L14** *Conceptual Mathematics*, excerpt, https://assets.cambridge.org/97805217/19162/excerpt/9780521719162_excerpt.pdf.
- **L15** Feferman (1977). **L16** SEP, "Structuralism in the Philosophy of Mathematics", https://plato.stanford.edu/entries/structuralism-mathematics/. **L17** SEP, "Category Theory".

---

## 1. Findings status

| Finding | State |
|---|---|
| Buffalo "1969–2000"; topos theory a "Buffalo" work | **Wrong.** Dalhousie 1969–71, where the topos work was done; Buffalo from 1974 [C, L9, L11] |
| "died … in Buffalo" | **Wrong.** Chapel Hill, North Carolina [C, L11] |
| Halting problem in the fixed-point paper | **Wrong.** Not in it; it names Cantor, Russell, Gödel, Tarski [C, L4] |
| 1962 quotation | **Misquoted.** The text: "This is the correct law of composition of conditional probabilities in physical and other situations" [C, L8] |
| "equivalent to a bounded version of ZFC for most mathematical purposes" | Imprecise. Exact: "Zermelo with bounded comprehension and choice"; with an eleventh axiom, replacement, as strong as ZFC [C, L12] |
| Adjoints only as free/forgetful; Kan and the critics unnamed | Open. §3 no. 3, §4 |
| "logic a branch of category theory — or … category theory a branch of logic" | Not found. In 1970 he wrote "in a sense logic is a special case of geometry" [C, L5] |
| Ehresmann as a philosopher taking up the Marxism; "eccentric" | She is a mathematician; claim unsupported. Cut |
| "Université de Montréal" | Not in any source opened. Cut |

## 2. Life

- Born 9 February 1937, Muncie, Indiana, on a farm. Indiana University, BA 1960. [C, L9, L11]
- PhD Columbia, 1963, under Eilenberg. Taught at Reed College 1963–64, then Zürich and Chicago. [C, L9]
- Dalhousie, Halifax, 1969–71; then Aarhus and Perugia; Buffalo from 1974, emeritus 2000. [C, L9, L11; L10 has 1973]
- Died 23 January 2023, Chapel Hill. [C, L11]

## 3. Key ideas

**1. Sets described by their maps (1964).** Written out of "a purely practical educational need", a first-year course at Reed. [C, L2] Leinster: it "is not a rival to set theory: it is set theory". [C, L12]
- "The substance of mathematics resides not in Substance … but in Form" (L2, p. 7). [C] The undefined terms are mappings, domain, codomain and composition, not membership.
- **The trouble with the usual sets** (Leinster). There, everything in a set is itself a set. Yet "accost a mathematician at random and ask them 'what are the elements of π?'", and they will think they misheard. [C, L12]
- **How a map can stand for an element.** A one-element set is one to which every set has exactly one map. A map *out of* it picks out one thing in the target. So "x is an element of A" is defined as: x is a map from 1 to A. "Elements are a special case of functions." [C, L2 Def. 1; L12]
- **He did not abolish elements.** "I never proposed 'Sets without elements'"; he dropped "the idea of elementhood as a primitive". [C, L9] Correct the page.
- **The bird** (Lawvere and Schanuel): from two maps, its shadow and its height, "you can reconstruct the entire flight". [C, L14; told in full in the Eilenberg note]

**2. A theory is a category, a model is a functor (thesis, 1963).** The laws of groups, say, form one category; each actual group is a functor from it into sets, a structure-keeping translation. "If we construe theories as categories, models are functors!" [C, L1, comments]

**3. Adjoints (1969, "Adjointness in Foundations").** Daniel Kan introduced adjoint functors (1958) [C, L17]; Lawvere argues for "the universality of the concept of adjointness", found also "to pervade logic". [C, L3, p. 3]
- **Plain idea.** Some steps cannot be undone exactly. An adjoint is the best possible stand-in for the missing inverse; SEP: "conceptual inverses". [C, L17]
- **Simplest example** (Fong and Spivak, Ex. 1.97–1.98). Multiply whole numbers by 3. Going back, 7 has no exact third; the two best answers are to round up (3) or down (2). Rounding up is the adjoint on one side, rounding down on the other. The rule: x/3 rounded up is at most y exactly when x is at most 3y. [C, L13; the 7 is S]
- **In logic.** From Y and X together Z follows, exactly when from Y alone it follows that if X then Z; so *and* and *if … then* are adjoint. [C, L17, there in symbols] "There is" and "for all" are the two adjoints to substitution, announced in 1963. [C, L9] "There is" works like a shadow: a point of the ground is dark if there is some height at which something stands above it. [S, after L3, p. 12]
- **Foundation in his sense.** The study of "what is universal in mathematics", not a "starting-point" or "justification". [C, L3, p. 3]
- **Formal and Conceptual.** "We manipulate algebraically a polynomial equation and visualize geometrically the corresponding curve." [C, L3] The page's quotations are correct.

**4. One theorem behind the paradoxes (1969, "Diagonal Arguments").** The likeness of the arguments of Cantor, Russell, Gödel and Tarski "suggests that these arguments should all be special cases of a single theorem". [C, L4, p. 3]
- **Plain version.** Put all yes/no lists in one table, one per row. Go down the diagonal and swap every answer: the new list differs from each row somewhere, so it was missing. [S, the usual telling of Cantor]
- His theorem turns this round: if a table *did* hold every list, every operation on answers would leave some answer fixed. Swapping yes and no fixes nothing; so there is no such table. "The famed 'diagonal argument' is of course just the contrapositive of our theorem." [C, L4, p. 5; wording S]

**5. Topos (1969–71, with Myles Tierney; "Quantifiers and Sheaves", 1970).**
- Grothendieck's toposes came from geometry; the two gave a short list of axioms for them. An elementary topos has enough logic "to develop most of 'ordinary mathematics'", and is "also a generalized topological space". [C, L17]
- **Way in** (Fong and Spivak). "Likes cats" sorts people into true and false; so a part of a set is the same as a map into {true, false}. In a topos something richer takes the place of that pair. [C, L13]
- **Sets that vary.** Lawvere wants sets not "divorced from time, space", but "more general sets which do in fact develop along such parameters". [C, L5] The answer to "is it so?" is then not yes or no but *where* or *when*: for a space, the truth values are its open regions. [C, L5, p. 330]
- "For such sets, usually logic is 'intuitionistic'": "it holds or it does not" is no longer a law. [C, L5; gloss S]
- Opening line: "The unity of opposites in the title is essentially that between logic and geometry, and there are compelling reasons for maintaining that geometry is the leading aspect." [C, L5, p. 329]

**6. Distance as a kind of arrow (1973, "Metric Spaces").** Going from a to b and on to c is never shorter than the direct distance. So arrows compose: a metric space is a category with a number, not a set of arrows, between two points. [C, L6, pp. 135–137] The page's quotation is correct: "by specializing the constructions and theorems of general category theory we can deduce a large part of *general* metric space theory" (p. 136). Distances need not be the same both ways: a city with one-way streets. [C, L13]

**7. In brief.** 1962 (published 2025): an arrow may give odds over outcomes rather than one outcome; point to `/positioning/subjects/c/ct/probability-and-entropy/`. [C, L8] 1967, Chicago lectures: the start of synthetic differential geometry, where infinitely small steps are real objects. [C, L9, L10]

## 4. Critics and replies

- **Mac Lane**, on first hearing: "Bill, this just won't work. You can't do sets without elements, sorry". [C, via L9, from *A Mathematical Autobiography*, 2005] He then sent the paper to the National Academy himself. [C, L9]
- **Solomon Feferman** (1977): to explain any structure, categories included, "we implicitly presume as understood the ideas of operation and collection" (p. 150); hence their "logical and psychological priority if not primacy". Thinking in arrows first he likens "to not needing to hear, once one has learned to compose music". [C, L15] Reply, Mac Lane's as Feferman reports it: the two foundations are "entirely equivalent". [C, L15]
- **Geoffrey Hellman** (2003): axioms for categories say what a category would be, not that there are any: "where do categories come from and where do they live?" [C, via L16] Reply, Colin McLarty (2004): Lawvere's axioms for sets, and for the category of categories, do assert that things exist. [C, via L16]

## 5. What other pages attribute to him

| Place | Wording | Backed? |
|---|---|---|
| persons/index.md:281 | "proposed category theory as the foundation of mathematics" | Narrow: "a foundation", in his sense (no. 3) |
| ct/index.md:43–45 | Toposes around 1970; ETCS; quantifiers as adjoints | Yes |
| ct/enriched-category-theory.md:23–34 | 1973 paper and 2002 commentary | Quotations correct, bar "mountainous region", not re-checked |
| ct/probability-and-entropy.md:16 | 1962 paper; "a monad" | Yes; the monad remark is in L8's abstract, dated 2020 |
| language/mathematics-as-language.md:52 | 1969 quotation | Correct |

## 6. References, ready to paste

Existing entries stay; 1962, 1964 and 1970 gain links. Copy kan-1958, hellman-2003 and mclarty-2004 from `subjects/c/ct/`.

- <span id="lawvere-1962"></span>**Lawvere, F. William** (1962). [The category of probabilistic mappings, with applications to stochastic processes, statistics, and pattern recognition](https://lawverearchives.com/wp-content/uploads/2025/07/1962.probmap.pdf). Manuscript; published by the Lawvere Archive, 2025.
- <span id="lawvere-1964"></span>**Lawvere, F. William** (1964). [An elementary theory of the category of sets](https://doi.org/10.1073/pnas.52.6.1506). *Proceedings of the National Academy of Sciences* 52(6): 1506–1511. [Open reprint](http://www.tac.mta.ca/tac/reprints/articles/11/tr11.pdf) of the long version: *Reprints in Theory and Applications of Categories* 11 (2005).
- <span id="lawvere-1970"></span>**Lawvere, F. William** (1970). [Quantifiers and sheaves](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf). In *Actes du Congrès International des Mathématiciens, Nice 1970*, vol. 1, 329–334. Paris: Gauthier-Villars.
- <span id="feferman-1977"></span>**[Feferman, Solomon](https://en.wikipedia.org/wiki/Solomon_Feferman)** (1977). [Categorical foundations and foundations of category theory](https://math.stanford.edu/~feferman/papers/Cat_founds.pdf). In R. E. Butts and J. Hintikka (eds), *Logic, Foundations of Mathematics, and Computability Theory*, 149–169. Dordrecht: Reidel.
- <span id="fong-2019"></span>**Fong, Brendan** and [David Spivak](https://en.wikipedia.org/wiki/David_Spivak) (2019). [*An Invitation to Applied Category Theory: Seven Sketches in Compositionality*](https://arxiv.org/abs/1803.05316). Cambridge: Cambridge University Press.
- <span id="leinster-2014"></span>**[Leinster, Tom](https://en.wikipedia.org/wiki/Tom_Leinster)** (2014). [Rethinking set theory](https://arxiv.org/abs/1212.6543). *American Mathematical Monthly* 121(5): 403–415.

External link for the life: L10.

## 7. Open checks and blocked sources

- Blocked: *Sets for Mathematics* excerpt (Cambridge); the University at Buffalo's notices; the Lawvere Archive's web pages (its PDFs open).
- Hellman and McLarty read only through SEP. No reference entry for the interview: where it was first printed is [U].

## 8. Placement and discard

**Options.** (a) Rebuilt page: sets by maps; theories and models; adjoints; diagonal theorem; topos; distance; critics. (b) No. 7 as a closing paragraph, or left to the subject pages. (c) The bird here or on the Eilenberg page, not both.

**Discard:** Isbell conjugation; the Kock–Lawvere axiom; the list of posts; politics; the page's praise.
