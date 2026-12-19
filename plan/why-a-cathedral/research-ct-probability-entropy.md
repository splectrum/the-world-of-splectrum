# Category theory, probability and entropy: research note

Purpose: to check at source, at headline level, the material for a new branch of the category theory subject, "Probability and entropy" (working title): categorical probability (Lawvere, Giry), Markov categories, entropy characterised categorically, and magnitude and diversity, with what else a fair overview must name. Neutral, research-level subject material in the field's voice. This is a working note, not a site page. Nothing here is a decision.

Marking: **[C]** = checked against a source I opened, named by its key in the Sources list ("via" when the source is secondary). **[U]** = unverified: memory, a search summary, or a source I could not open. Quotations are as found.

---

## 0. What the site holds (checked 2026-12-19)

- **Category theory hub** (`docs/positioning/subjects/c/ct/index.md`): sections What is category theory?; Enriched category theory; Higher categories; Category theory of language; Where it lives now. Nothing on probability, statistics, Markov kernels, monads or entropy.
- **What is category theory?** (`ct/what-is-category-theory.md`): categories, functors, natural transformations, Yoneda. **No monads, adjunctions or monoidal categories.** A branch that speaks of the Giry monad, Kleisli categories or Markov categories (symmetric monoidal) has no core page to lean on; see § 7, option C.
- **Enriched category theory** (`ct/enriched-category-theory.md`): [0, 1] with multiplication as a base ("Probabilities"), minus-log to distances, Lawvere 1973, Isbell conjugation; names Leinster once (reflexive completion, with Avery, 2021). No magnitude.
- **Category theory of language** (`ct/category-theory-of-language.md`): carries Bradley and Vigneaux, the magnitude paper (TAC 2025), with the Tsallis/Shannon quotation. "Magnitude, a general measure of size" is stated there with no backing page for magnitude.
- **Entropy subject** (`docs/positioning/subjects/e/entropy/index.md`): Shannon–Khinchin axioms; Rényi (1961), relative entropy, cross entropy; Tsallis "a well-defined functional" with the non-extensive programme contested; ecology: Margalef, Jost (2006), Hill numbers as "the effective-number transforms of the Rényi entropies", Hurlbert. **No categorical material, no Leinster, no magnitude, no Baez–Fritz–Leinster.**
- **Thermodynamics bundle**, *What entropy is*: Jaynes and the epistemic reading (relevant only if a relative-entropy line touches Bayesian readings; not needed).
- **Lawvere** (`persons/l/lawvere.md`): nothing on probability; the 1962 work is not on the page.
- **Persons:** no page for Giry, Fritz, Cho, Jacobs, Baez, Leinster, Perrone, Golubtsov, Čencov, Vigneaux, Baudot, Bennequin, Smithe, Culbertson, Sturtz. Pages that touch the branch: `shannon`, `fisher` (R. A. Fisher, the statistician), `friston` (relevant to Smithe's Bayesian lenses only), `lawvere`, `eilenberg`, `mac-lane`.
- **Slug collisions:** `b/bradley` is F. H. Bradley (1846–1924), not Tai-Danae Bradley (her note proposes its own slug). No `baez`, `leinster`, `fritz`, `giry` slug exists. "Fritz" on the site is only Fritz Haber (external link on the Planck page).
- **Plan context** (`plan/why-a-cathedral/plan.md`): category theory as the central subject with satellites for "probability, information and entropy, learning dynamics"; item 4 already plans a line on the entropy subject (Tsallis; magnitude, one line).

---

## 1. Categorical probability: Lawvere (1962) and Giry (1982)

**Lawvere, "The Category of Probabilistic Mappings, With Applications to Stochastic Processes, Statistics, and Pattern Recognition" (1962).**
- **What.** Objects are measurable spaces; a probabilistic mapping from Ω to Ω′ "assigns, to each point in Ω, a probability measure on Ω′, and does so in a measurable way" (§2.1). Every measurable function is one, sending a point to the one-point measure: "Probabilistic mappings of this special sort we call deterministic" (§2.2). Composition is by integration, and "This is the correct law for composition of conditional probabilities in physical and other situations" (§2.3). Section 3 treats decision problems, stochastic processes and Markov processes as diagrams in the category (Markov processes as the endomorphisms) [C, S1 pp. 5–6 of the notes, read as images; S2].
- **The monad, in his later words.** "Section 2 establishes that there is an adjointness between deterministic and probabilistic mappings, hence there is, by composition, a monad, (according to now-standard terminology) whose unit is traditionally named after Dirac" (abstract dated 27 June 2020) [C, S2].
- **Status: not seminar notes.** The document circulated as "seminar handout notes" (Kirk Sturtz's cover note on the nLab scan [C, S1]); nLab marks that statement of origin "wrong" and quotes Lawvere (2020 video): "the document corresponding to that was not part of a seminar, as some of the circulations say" [C via S3]. In the commentary Lawvere calls it "an Appendix to an Appendix of a large SECRET document", for a study on verification for Kennedy's Arms Control and Disarmament Agency; dated "Spring 1962" [C, S2]. Published posthumously by the Lawvere Archive, 14 July 2025, with an abstract (27 June 2020) and author commentary (2 July 2020) [C, S2]. A copy (headed "G.-C. Rota" in handwriting) became public through nLab [C, S1; "2012" for its availability is nLab's, U].
- **His later emphasis, for the enriched link.** He would now enlarge "from the Kleisli category to the Eilenberg–Moore category" (convex sets), and noted that his student Xiao-Qing Meng showed the canonical metric on convex sets makes "the whole enriched category theory over convex sets ... naturally re-enriched by a notion of nearness" [C, S2]. One clause at most; it ties to the enriched piece and to Lawvere 1973.
- **Proposal for a page:** "unpublished notes of 1962 (published 2025)" or "an unpublished 1962 document"; not "seminar notes". The arms-control story is detail: one clause on the Lawvere page at most, none on the subject.

**Giry, "A categorical approach to probability theory" (1982).**
- **Bibliography.** In B. Banaschewski (ed.), *Categorical Aspects of Topology and Analysis* (Ottawa, 1980), Lecture Notes in Mathematics 915, Springer 1982, pp. 68–85; author at the Amiens category-theory group; cites "F. W. Lawvere, The category of probabilistic mappings, Preprint, 1962" [C, S4, Springer page and reference list]. Text not opened (paywall).
- **What.** The Giry monad sends a space to the space of probability measures on it; unit: the Dirac measure; the Kleisli arrows are Markov kernels, so the Kleisli category is the category of Markov kernels (Stoch). Giry gave the version on measurable spaces and a version on Polish spaces [C via S3]. Fritz: "The construction of Stoch as a Kleisli category was made explicit in 1982 by Giry [49, Section 4], using what we now call the Giry monad based only on Lawvere's ideas" [C via S5, p. 18].
- **Headline in plain words** (proposal): a random process, an arrow that sends each input to a probability distribution over outputs, is an arrow of a category; composing such arrows is chaining conditional probabilities; the ordinary functions sit inside as the arrows with no randomness. The monad is the construction that turns "space" into "space of probability distributions on it", and its Kleisli category is the category of such random arrows.
- **Others, one clause:** Čencov considered the same category in 1965 as "the category of statistical decision rules", "apparently independently" [C via S5, p. 18]; see § 5.
- nLab notes "a few minor analytically incorrect points and gaps in proofs" in Giry's paper, "observed by later authors" [C via S3]. Detail; discard.

---

## 2. Markov categories

**Cho and Jacobs, "Disintegration and Bayesian inversion via string diagrams"** (arXiv 2017; *Mathematical Structures in Computer Science* 29 (2019) 938–971) [C, S6].
- Start from "joint = conditional · marginal" (p. 1). Work in a symmetric monoidal category of channels with copying and discarding ("affine CD-categories", CD for copy/discard), draw everything as string diagrams, and define **disintegration** (from a joint state to a conditional channel) and **Bayesian inversion** (a channel turned round, given a state) abstractly; prove basic results of conditional probability, including conditional independence, in that language [C, S6 abstract and pp. 1–3; S5 p. 9].
- They place it among categorical approaches to Bayesian conditioning (Culbertson and Sturtz, 2014; Staton and others; Jacobs's effectus theory) [C, S6 p. 2].

**Fritz, "A synthetic approach to Markov kernels, conditional independence and theorems on sufficient statistics"** (arXiv 2019; *Advances in Mathematics* 370 (2020) 107239) [C, S5].
- **Definition.** "A Markov category C is a symmetric monoidal category in which every object X ∈ C is equipped with a commutative comonoid structure given by a comultiplication copy_X : X → X ⊗ X and a counit del_X : X → I", with discarding natural (Def. 2.1); a morphism is thought of as a Markov kernel, assigning "to every input value a probability distribution over output values" [C, S5 p. 10]. The name is his: "we introduce a catchier term" for Cho and Jacobs's affine CD-categories [C, S5 p. 9].
- **What it does,** in his abstract: "conditioning and disintegration; various versions of conditional independence and its standard properties; conditional products; almost surely; sufficient statistics; versions of theorems on sufficient statistics due to Fisher–Neyman, Basu, and Bahadur", with "a uniform treatment of various types of probability theory, including discrete probability theory, measure-theoretic probability with general measurable spaces, Gaussian probability, stochastic processes" [C, S5].
- **The aim,** his analogy: working with measure theory directly "is similar to programming a computer directly in terms of machine code"; "synthetic" as in Euclid against Descartes [C, S5 pp. 2–3].
- **His own limit (body, not closer):** "we certainly cannot claim that our formalism in its present form is as solid or as definite as the theory of abelian categories", though it "has the potential to become a new paradigm for the mathematical foundations of probability and statistics" [C, S5 p. 3].
- **Predecessors he names:** Golubtsov's categories of "information transformers" (1990s–2002), Cho and Jacobs, Fong's study of Bayesian networks (thesis, arXiv 2013; "somewhat implicitly"); behind them "categorical probability has been initiated by the work of Lawvere [80] and Giry [49]" [C, S5 pp. 7, 9].
- **Also from the paper:** Bayesian inversion as a dagger functor, solving a problem of Clerc, Danos, Dahlqvist and Garnier [C, S5 p. 6]. Detail; discard.

**De Finetti.** Fritz, Gonda and Perrone, "De Finetti's Theorem in Categorical Probability" (*Journal of Stochastic Analysis* 2(4), 2021): a new proof of de Finetti's theorem on exchangeable sequences "phrased in the language of Markov categories", with the measure-theoretic version for standard Borel spaces "an instance of this result" [C, S7 abstract]. One sentence.

**Headline for a page** (proposal): Markov categories axiomatise what any system of random processes has (sequential composition, running side by side, copying and discarding values) and nothing more; conditioning, independence and the classical theorems on sufficient statistics are then proved once, with diagrams, and hold at once for discrete, measure-theoretic and Gaussian probability alike.

---

## 3. Entropy characterised categorically

**Baez, Fritz and Leinster, "A characterization of entropy in terms of information loss"** (arXiv June 2011; *Entropy* 13(11) (2011) 1945–1957) [C, S8; journal data C, S8 and S11].
- **Shift.** Not the entropy of a distribution but the change of entropy along a measure-preserving function between finite probability spaces (the category FinProb); since such a map can merge points but not split them, entropy can only fall, the "information loss". A distribution's own entropy is the loss of the map to the one-point space [C, S8 pp. 1–2].
- **Theorem, in their words:** "Shannon entropy gives the only concept of information loss that is functorial, convex-linear and continuous" (abstract); functoriality means "the amount of information lost in the whole process is the sum of the amounts lost at each stage"; conclusion F(f) = c(H(p) − H(q)) [C, S8 p. 2].
- **Quotation a page could use:** "The charm of this result is that the first two hypotheses look like linear conditions, and none of the hypotheses hint at any special role for the function −p ln p, but it emerges in the conclusion. The key here is a result of Faddeev" [C, S8 p. 2].
- **Tsallis:** replacing homogeneity by F(λf) = λ^α F(f) gives "the so-called Tsallis entropy of order α" [C, S8 p. 3].
- **Predecessors they name:** Faddeev (1956) and Furuichi [C, S8 abstract]. Name both in a clause.

**Baez and Fritz, "A Bayesian characterization of relative entropy"** (arXiv 2014; *Theory and Applications of Categories* 29 no. 16 (2014) 421–456) [C, S9].
- In a category FinStat a morphism is a measurement, a measure-preserving f : X → Y, with a "hypothesis" s, a stochastic right inverse saying what the state was likely to be given the reading. The relative entropy of the true distribution against the prior that s produces is a functor to [0, ∞] (composite measurements add), and "any convex linear, lower semicontinuous functor from FinStat to the additive monoid [0, ∞] which vanishes when s is optimal must be a scalar multiple of this relative entropy" [C, S9 abstract, pp. 1–3]. Relative entropy is read as "the expected amount of information gained when we discover the probability distribution is really q, when we had thought it was p" [C, S9 p. 2]. "Inspired by the work of Petz" [C, S9].
- **Later, one clause:** Gagné and Panangaden extended it to standard Borel spaces, "in the spirit of Baez and Fritz" (arXiv 2017; *Logical Methods in Computer Science* 19(4), 2023) [C, S10 abstract].

**Entropy from operads.** Leinster's book, ch. 12 "The categorical origins of entropy": a general categorical construction which, "when given as input the real line and the notion of finite probability distribution, automatically produces as output the notion of Shannon entropy"; "even in the pure-mathematical heartlands of algebra and topology, entropy is inescapable" [C, S11 p. 368]. Bradley's "Entropy as a Topological Operad Derivation" (*Entropy* 23(9), 2021, 1195) is a companion result, relying on Faddeev and "a recent variation given by Leinster" [C, S7 abstract; already in `persons/bradley-td-research.md`]. One sentence for both.

**Headline for a page** (proposal): characterised by how it behaves along the arrows of a category of probability spaces, entropy is forced: Shannon entropy is the only measure of information lost by a process that adds up over stages, respects mixing and varies continuously; relative entropy is the only such measure of what a measurement with a hypothesis teaches; Tsallis entropy appears when one condition is bent.

---

## 4. Magnitude, diversity and entropy (Leinster)

- **Magnitude.** Leinster defined the Euler characteristic of a (finite) category ("The Euler characteristic of a category", *Documenta Mathematica* 13 (2008) 21–49) and, renaming it magnitude, generalised it to enriched categories; specialised to metric spaces it gives "The magnitude of metric spaces" (arXiv 2010; *Documenta Mathematica* 18 (2013) 857–905); "The basic ideas of this paper were first written up in a 2008 internet posting" [C, S12 pp. 1–3; bibliography C, S13].
  - Quotation: "Many mathematical objects carry a canonical notion of size. Sets have cardinality, vector spaces have dimension, topological spaces have Euler characteristic, and probability spaces have entropy. This work adds a new item to the list: metric spaces have magnitude" [C, S12 p. 1].
  - Plain: the magnitude of a finite metric space "can be thought of as the 'effective number of points'"; a line segment of length t has magnitude 1 + t/2; from the magnitudes of all rescalings one recovers volume, surface area and Minkowski dimension under conditions (Barceló–Carbery, Gimperlein–Goffeng, Meckes) [C, S12 pp. 2–3; S11 Introduction pp. 8–9].
  - Magnitude homology (Hepworth and Willerton for graphs; Leinster and Shulman in general) has magnitude as its Euler characteristic [C, S11 p. 8]. One clause; Bradley and Vigneaux use it [C, S14 abstract].
- **The ecology coincidence.** "While the author's motivation was category-theoretic, magnitude had already arisen in work on the quantification of biodiversity. In 1994, Solow and Polasky ... isolated a particular quantity that they called the 'effective number of species'. It is the same as our magnitude" [C, S12 p. 2; also S11 p. 9, where they remark only that it "has some appealing properties"]. Magnitude is "closely related to maximum diversity": maximum diversity is always the magnitude of some subspace, often of the whole space [C, S11 p. 9]. Leinster and Meckes, "Maximizing diversity in biology and beyond" (*Entropy* 18, 2016) [C, S13 listing].
- ***Entropy and Diversity: The Axiomatic Approach*** (Cambridge University Press, 2021; arXiv 2012.02113) [C, S11]. "This work grew out of a general category-theoretic study of size" [C, S11 p. 7].
  - **Hill numbers, Rényi, Tsallis.** The Hill number of order q is D_q = exp H_q (Rényi entropy) and S_q = ln_q D_q (q-logarithmic entropy); the three are related by increasing invertible transformations, so the Hill numbers are the Rényi or q-logarithmic entropies "converted into effective numbers"; named after Mark Hill, "who introduced them in 1973 as measures of diversity (building on Rényi's work)" [C, S11 pp. 114–115].
  - **Jost and the axiomatic point.** Using Shannon entropy for percentage changes gives "logical absurdities" (a plague killing 90% of species "but only causes a 17% drop in 'diversity'"); the exponential should be used; Jost "noted that all of the Hill numbers D_q do behave logically", and the book proves "the Hill numbers are in fact the only measures of diversity satisfying certain logically fundamental properties" (for abundance-only models) [C, S11 p. 10]. This is the entropy subject's Jost line, taken further.
  - **Similarity-sensitive diversity** (Leinster and Cobbold, "Measuring diversity: the importance of species similarity", *Ecology* 93 (2012) 477–489 [C, S13 listing]): diversity for a distribution on a set "with an assigned degree of similarity between each pair of points (This includes any finite metric space or graph.)" [C, S11 p. 7]. Ties diversity to metric spaces, hence to magnitude.
  - **Pielou's caution, quoted in the book:** indices "should be calculated for the light (not the shadow) they cast on genuine ecological problems"; Leinster: a biological measure "must be justifiable in purely biological terms, rather than by borrowing authority from information theory, category theory, or any other field" [C, S11 pp. 9–10]. A field-internal caution the page can carry in one sentence.
- **How Bradley and Vigneaux build on it** (TAC 44 (2025) no. 37, 1256–1281) [C, S14 pp. 1–3]: they take the minus-log of a language model's next-token probabilities as a generalized metric space (citing Lawvere 1973), and compute "a fundamental invariant of enriched categories—their magnitude", "the 'size' of an enriched category [Leinster, 2008, 2013]", using Rota's Möbius inversion "later extended by Leinster and Shulman [2021]"; result: a sum over prompts of t-logarithmic (Tsallis) entropies plus the number of possible outputs; the derivative gives Shannon entropies, "which justifies seeing magnitude as a partition function"; magnitude homology "Following Leinster and Shulman". Vigneaux's own background is information cohomology (§ 5). The detail stays on the language piece, which already carries it; the new piece points there.
- **Headline for a page** (proposal): magnitude, Leinster's size invariant for enriched categories, turns out on metric spaces to be the "effective number of points", the same quantity ecologists had found as an effective number of species, and close kin to maximum diversity; the diversity measures it connects to are the Hill numbers, which are the Rényi and Tsallis entropies turned into effective numbers.

---

## 5. Other headlines a fair overview must name (one to three sentences each)

- **Information geometry (Čencov).** Čencov studied the category of Markov kernels as the category of "statistical decision rules" from 1965 (*Dokl. Akad. Nauk SSSR* 164, 1965; monograph 1972, AMS translation *Statistical Decision Rules and Optimal Inference*, 1982), independently of Lawvere and Giry [C via S5 pp. 8, 18]. In it "the Fisher information metric is shown to be the unique metric tensor (up to a scaling factor) yielding statistical invariance under Markov morphisms" [C via S15, Nielsen, p. 41]. Amari named "information geometry" in 1985 [C via S15]. Monograph not opened [U at source].
- **Information cohomology.** Baudot and Bennequin, "The homological nature of entropy" (*Entropy* 17(5) (2015) 3253–3318): entropy as "a universal co-homological class", "the first homological invariant of a structure of information" [C via S16, MiS preprint page as relayed by the fetch tool; journal text blocked]. Vigneaux extended it ("Information structures and their cohomology", TAC 35 (2020) no. 38): "The only 1-cocycles are Shannon entropy or Tsallis α-entropy, depending on the value of the parameter" [C, S17 abstract]. Worth one sentence: it is the second author of the magnitude paper's own line.
- **Enriched Markov categories and information theory.** Perrone, "Markov Categories and Entropy" (*IEEE Transactions on Information Theory* 70(3), 2024): "several quantitative aspects of information theory can be captured by an enriched version of Markov categories, where the spaces of morphisms are equipped with a divergence or even a metric"; entropy, mutual information, data processing inequalities [C, S18 abstract]. One sentence; it joins the Markov and enriched branches.
- **Categorical Bayesian inference.** Culbertson and Sturtz, "A categorical foundation for Bayesian probability" (*Applied Categorical Structures* 22 (2014) 647): from a prior and a sampling distribution, an inference map in the opposite direction, "unique up to a set of measure zero" [C, S19 abstract]. Smithe's "Bayesian lenses": Bayesian inversions "compose according to the compositional lens pattern" (2021), part of a "compositional account of active inference and the Bayesian brain" (thesis, 2022) [C, S20 abstracts]. One sentence; the site's Friston page is the only existing anchor.
- **Probabilistic programming.** Heunen, Kammar, Staton and Yang, quasi-Borel spaces (LICS 2017): measurable spaces do not form a cartesian closed category, so higher-order probabilistic programs need "a new formalization of probability theory replacing measurable spaces" [C, S21 abstract]. One clause.
- **Bayesian networks.** Fong, *Causal Theories: A Categorical Perspective on Bayesian Networks* (thesis, arXiv 2013) [C, S22 abstract; Fritz's credit C, S5 p. 9]. One clause or discard.
- **Not checked, mention only if a source is opened:** Jacobs's book on structured probabilistic reasoning (Fritz calls it "the first book-length treatment", [C via S5 p. 7], title and status U); Gromov, "In a search for a structure, Part 1: On entropy" (2013) [U]; Coecke and Spekkens on quantum Bayesian inference [C via S5 p. 8, one clause at most].
- **No critic found.** I found no named critic of categorical probability as a programme; Fritz's own caveat (§ 2) is the field's stated limit. Not searched in depth; see open checks.

---

## 6. Word test

- **"Giry monad"** is the later name; Lawvere wrote "probabilistic mappings" and (1962) used no monad language; "monad" is his 2020 gloss "according to now-standard terminology" [C, S2]. nLab calls it "Lawvere/Giry monad" in places [C, S3].
- **"Markov category"** is Fritz's coinage for Cho and Jacobs's "affine CD-category" [C, S5 p. 9]. Golubtsov's "information transformers" are "technically slightly different" [C, S5 p. 7 n. 4]. Lawvere's commentary also mentions Moscow lectures on a "Markov category" in the 1960s [C, S2], an unrelated older use; do not conflate.
- **"Information loss"** is Baez–Fritz–Leinster's term for a change of entropy along a map, "a special case of conditional entropy" [C, S8]; not loss in a physical sense.
- **"Tsallis entropy"** is the common name; Leinster calls them "q-logarithmic entropies", first in Havrda and Charvát (1967), rediscovered several times, "and of not perpetuating a misattribution" [C, S11 p. 95]; Bradley and Vigneaux write "t-logarithmic (Tsallis)" [C, S14]. A page names both; the entropy subject could take the Havrda–Charvát clause.
- **"Magnitude"** is Leinster's renaming of the Euler characteristic of a category ("Rebaptizing Euler characteristic as 'magnitude' to avoid a potential ambiguity") [C, S12 p. 2]. "Effective number of species" is Solow and Polasky's term; "effective number" is the ecologists' (Jost's) [C, S11].
- **"Synthetic"** probability is Fritz's term, against "analytic" (measure-theoretic) [C, S5 p. 3]; nLab uses it too [C, S3].
- **"Diversity"** in Leinster is a measure on a distribution (Hill numbers, similarity-sensitive); not a general term.

---

## 7. Placement options

**A. The branch: hub entry plus one piece page.** Working title *Probability and entropy*; slug proposal `ct/probability-and-entropy`.
- *Hub position* (the skeleton is fixed in final order, so adding a section is Jules's call): (i) right after Enriched category theory, since magnitude and Perrone's enriched Markov categories build on it and the language piece leans on magnitude; or (ii) after Higher categories, as the last mathematical branch before the applied one. (i) reads better for the language piece.
- *Hub entry* (two lines): random processes as arrows (Lawvere 1962, Giry 1982) and Markov categories (Cho and Jacobs, Fritz); entropy and relative entropy characterised by how they behave along arrows (Baez, Fritz and Leinster); magnitude, diversity and the Hill numbers (Leinster).
- *Piece outline:*
  1. Intro: two to three sentences (probability, statistics and information theory treated with arrows; two lines: structure of random processes, and the measures of information along them).
  2. **Random processes as arrows**: Lawvere 1962, Giry 1982, Kleisli category of Markov kernels; Čencov in a clause. Two to four sentences.
  3. **Markov categories**: copy and discard; conditioning, independence, sufficient statistics proved once for discrete, measure-theoretic and Gaussian probability; Fritz's caveat in his words; de Finetti in a sentence; Bayesian inversion with Culbertson–Sturtz and Smithe in a sentence. One paragraph.
  4. **Entropy from the arrows**: Baez–Fritz–Leinster with the "charm" quotation; Baez–Fritz relative entropy; operads (Leinster, Bradley) in a sentence. Detail here, as the capture's S4 (entropy) and the entropy subject lean on it.
  5. **Magnitude and diversity**: magnitude of enriched categories and metric spaces, Solow–Polasky, maximum diversity, Hill numbers as effective numbers of Rényi and Tsallis entropies, similarity-sensitive diversity, Pielou's caution; Bradley–Vigneaux as one pointer line to the language piece. Detail here: it backs the language piece's "magnitude, a general measure of size", which has no backing page now.
  6. **Further lines** (a sentence each): information geometry (Čencov, Fisher metric uniqueness), information cohomology (Baudot–Bennequin, Vigneaux), enriched Markov categories (Perrone), probabilistic programming (quasi-Borel spaces).
  7. Key works; See also (entropy subject, across; nothing else unless the body misses it).
- *Detail vs summary:* sections 4 and 5 carry detail (leaned on by the language piece, the entropy subject and the capture's entropy strand); 2, 3 and 6 are summaries, unless Jules sees a lean for Markov categories (e.g. the glossary's *continuation*, "weighted by what could follow", reads close to a Markov kernel: a SPLectrum-side reading for the language section, not for this page).

**B. Monads on the core page.** *What is category theory?* lacks adjunctions and monads (and monoidal categories, which Markov categories and DisCoCat both need). Option: a short *Adjunctions and monads* entry under Core ideas (Kleisli category in one sentence), so the branch does not explain them in passing. Backing flows down: the core page is the backing for the term.

**C. Entropy subject, across** (plan item 4, now backed): in *Information theory*: one sentence on Baez–Fritz–Leinster (Shannon entropy as the only functorial, convex-linear, continuous information loss), linking to the piece; in *Ecology*, after Jost: Leinster's axiomatic result that the Hill numbers are the only diversity measures with the logical properties, magnitude and maximum diversity in a clause; for Tsallis, the Havrda–Charvát (1967) clause. The piece links back to the entropy subject at its first mention of Shannon entropy or Hill numbers.

**D. Lawvere page (ripple):** two sentences in the body: the 1962 document on probabilistic mappings (Markov kernels as the arrows of a category, the deterministic maps inside it, the adjunction that is now called the Giry monad), written for a study for the Arms Control and Disarmament Agency and published by the Lawvere Archive in 2025; Giry published the construction in 1982. Key works: "The Category of Probabilistic Mappings" (1962; Lawvere Archive, 2025). The afterlife (Markov categories) stays on the subject.

**E. Enriched piece, one clause:** under *Probabilities*, a pointer that magnitude (Leinster) is an invariant of enriched categories, with the link to the new piece. Optional.

**F. Shannon page:** nothing; the categorical characterisation is the subject's afterlife.

**Linking summary.** Subject ↔ subject both ways: the piece links to the entropy subject and the language and enriched pieces; the entropy subject links to the piece. Persons: Lawvere (internal), Shannon at first mention of his entropy where it says something about his work (otherwise not), Friston only if the Smithe sentence is kept and says something about active inference. "Fisher information" and "Fisher–Neyman" are compound terms: no link to `fisher`. Everyone else external.

---

## 8. Person pages: discussion list (collaborative call, nothing proposed as admitted)

- **Tom Leinster**: the strongest case if the branch is built: magnitude, the axiomatic diversity book, co-author of the entropy characterisation, credited in the enriched piece (reflexive completion) and behind Bradley–Vigneaux. Importance within SPLectrum depends on how far the entropy and "size" strand goes.
- **Tobias Fritz**: Markov categories and both characterisation papers; principal of the synthetic-probability line. Case rises if Markov categories get more than a summary.
- **John Baez**: co-author of both characterisations; wide expository role (and his "Isbell duality" note). His importance to the site is broader than this branch; raise only if a strand needs him.
- **Michèle Giry**: one paper; external link.
- **Bart Jacobs, Kenta Cho, Paolo Perrone, Peter Golubtsov, Nikolai Čencov, Pierre Baudot, Daniel Bennequin, Juan Pablo Vigneaux, Toby Smithe**: external by default. Vigneaux is the one to watch if the language section leans on the magnitude paper beyond what the language piece holds.

---

## 9. Open checks

- Giry 1982 at source (Springer, paywalled): what Section 4 says, in her words; whether she names the monad.
- Lawvere's 2020 video remark (YouTube, Patterson talk, 6 June 2020, 1:00:20) is quoted via nLab only; the 2025 commentary (S2) covers the same ground in print, so the page can use S2.
- The year the Rota copy became public ("2012", nLab) [U].
- Baudot–Bennequin journal text (MDPI blocked); the abstract phrases are from the MiS preprint page as relayed by the fetch tool: re-check verbatim before quoting.
- Čencov's monograph (1972/1982) not opened; the Fisher-metric uniqueness is as Nielsen states it.
- Jacobs's book: title, publisher, status.
- *Entropy* 13 (2011) published version not opened; quotations are from arXiv v3 (18 November 2011), after acceptance. Same for Baez–Fritz (arXiv v2, 11 July 2014).
- A named critic of the programme, if a page wants a closer: none found; search not exhaustive.
- Lawvere's 2020 abstract speaks of "historical events that occurred in the mid-1960s" while dating the document "Spring 1962" and naming the Cuban missile crisis year [C, S2]: a page keeps 1962.

## 10. Blocked sources

- link.springer.com: Giry's chapter (paywall; metadata and references read).
- mdpi.com (403): Baudot–Bennequin; the *Entropy* versions of Baez–Fritz–Leinster and Bradley 2021.
- bookstore.ams.org (403): Čencov's monograph page.
- www.maths.ed.ac.uk/~tl/papers/ (403); the homepage itself was reachable.

## 11. Discard list

- The arms-control and espionage story in Lawvere's commentary beyond one clause on his page; his complaint about a Russian document reproducing his thesis without attribution (priority staging).
- The detailed history of who first had Stoch (Lawvere, Čencov, Morse and Sacksteder 1966, de la Tullaye 1971): one clause for Čencov, no more.
- Giry on Polish spaces, Radon monads, codensity presentations (Avery, Van Belle, Sturtz), Eilenberg–Moore algebras of the Giry monad.
- Fritz's further axioms (randomness pushback, positivity, causality), the strictification theorem, Basu and Bahadur beyond naming; the Clerc–Danos–Dahlqvist–Garnier problem.
- Faddeev's and Furuichi's proofs; Petz; FinStat details; lower semicontinuity.
- Magnitude in integral geometry beyond one sentence (intrinsic volumes conjecture, Leinster–Willerton asymptotics); magnitude of graphs and algebras; entropy modulo a prime; the book's chapters on means, value and metacommunities.
- Topological information data analysis (Baudot and others, 2019); Vigneaux's finite-vector-space entropies; his 2026 LLM syntax paper with "similarity-aware entropy" (a possible later item for the language piece, not this one).
- Quantum categorical probability beyond one clause.

---

## Sources

- **S1** F. W. Lawvere, "The Category of Probabilistic Mappings" (1962), scan with Kirk Sturtz's cover note and a 2011 Lawvere–Sturtz email, https://ncatlab.org/nlab/files/lawvereprobability1962.pdf. Read: cover note, pp. 2, 5–6 of the notes as images, §3 and the email in OCR.
- **S2** F. W. Lawvere, *The Category of Probabilistic Mappings, With Applications to Stochastic Processes, Statistics, and Pattern Recognition*, Lawvere Archive posthumous publication, 14 July 2025, with abstract (27 June 2020) and author commentary (2 July 2020), https://www.lawverearchives.com/wp-content/uploads/2025/07/1962.probmap.pdf. Read: abstract, commentary pp. 2–7, references.
- **S3** nLab, "Giry monad" (Idea, Definition, Kleisli category, History, References) and "category-theoretic approaches to probability theory" (Idea, Main structures).
- **S4** Springer page for M. Giry, "A categorical approach to probability theory", LNM 915 (1982) 68–85, doi:10.1007/BFb0092872: metadata and reference list only.
- **S5** T. Fritz, "A synthetic approach to Markov kernels, conditional independence and theorems on sufficient statistics", arXiv:1908.07021v8 (31 May 2020); *Adv. Math.* 370 (2020) 107239. Read: abstract, §1 (pp. 2–8), §2 opening and Def. 2.1 (pp. 9–10), §4 history (p. 18), references.
- **S6** K. Cho, B. Jacobs, "Disintegration and Bayesian inversion via string diagrams", arXiv:1709.00322v3 (8 Feb 2019); *MSCS* 29 (2019) 938–971. Read: abstract, §1 (pp. 1–3).
- **S7** arXiv abstracts: Fritz, Gonda, Perrone, arXiv:2105.02639 (*J. Stoch. Anal.* 2(4), 2021); Bradley, arXiv:2107.09581 (*Entropy* 23(9), 2021, 1195).
- **S8** J. C. Baez, T. Fritz, T. Leinster, "A characterization of entropy in terms of information loss", arXiv:1106.1791v3 (18 Nov 2011); *Entropy* 13(11) (2011) 1945–1957. Read: abstract, §1, §2 opening.
- **S9** J. C. Baez, T. Fritz, "A Bayesian characterization of relative entropy", arXiv:1402.3067v2 (11 Jul 2014); *TAC* 29 no. 16 (2014) 421–456. Read: abstract, §1 (pp. 1–3).
- **S10** N. Gagné, P. Panangaden, arXiv:1703.08853 abstract (*LMCS* 19(4), 2023).
- **S11** T. Leinster, *Entropy and Diversity: The Axiomatic Approach* (CUP, 2021), author's version arXiv:2012.02113. Read: contents, Introduction pp. 5–11, §4.1 Remark 4.1.4 (p. 95), §4.3 Def. 4.3.4 and following (pp. 114–115), ch. 12 opening (pp. 368–369).
- **S12** T. Leinster, "The magnitude of metric spaces", arXiv:1012.5857v3 (22 Jan 2011). Read: abstract, Introduction, Related work (pp. 1–3).
- **S13** T. Leinster, homepage publication list, https://www.maths.ed.ac.uk/~tl/ (journal data for the 2008, 2011, 2012, 2013 and 2016 papers).
- **S14** T.-D. Bradley, J. P. Vigneaux, "The magnitude of categories of texts enriched by language models", arXiv:2501.06662v2 (24 Nov 2025); *TAC* 44 (2025) no. 37, 1256–1281. Read: abstract, §1 (pp. 1–3).
- **S15** F. Nielsen, "An elementary introduction to information geometry", arXiv:1808.08271. Read: the history passage (pp. 41–42).
- **S16** MiS Preprint 10/2015 page for P. Baudot, D. Bennequin, "The homological nature of entropy" (*Entropy* 17(5) (2015) 3253–3318), via the fetch tool's summary.
- **S17** J. P. Vigneaux, "Information structures and their cohomology", arXiv:1709.07807 abstract (*TAC* 35 (2020) no. 38, 1476–1529).
- **S18** P. Perrone, "Markov Categories and Entropy", arXiv:2212.11719 abstract (*IEEE Trans. Inf. Theory* 70(3), 2024).
- **S19** J. Culbertson, K. Sturtz, "A categorical foundation for Bayesian probability", arXiv:1205.1488 abstract (*Appl. Categ. Struct.* 22 (2014) 647).
- **S20** T. St C. Smithe, arXiv:2109.04461 and arXiv:2212.12538 abstracts.
- **S21** C. Heunen, O. Kammar, S. Staton, H. Yang, "A Convenient Category for Higher-Order Probability Theory", arXiv:1701.02547 abstract (LICS 2017).
- **S22** B. Fong, *Causal Theories: A Categorical Perspective on Bayesian Networks*, arXiv:1301.6201 abstract.

---

## Cold check (2026-12-19)

A second researcher re-opened nearly every source. Bibliographic data match; these corrections apply over the note:

- **Lawvere's sentence, two editions.** 1962 typescript (nLab scan): "the correct law **for** composition of conditional probabilities"; 2025 Lawvere Archive edition (p. 14): "This is the correct law **of** composition of conditional probabilities in physical and other situations." Quote the edition cited.
- **Hill numbers.** Leinster (*Entropy and Diversity*, p. 115): "the Hill numbers are the result of taking either the Rényi entropies Hq or the q-logarithmic entropies Sq and converting them into effective numbers." Quote that or paraphrase.
- **Giry:** "Ottawa, 1980" is nLab's, not Springer's (Springer: LNM 915, pp. 68–85, cites Lawvere's 1962 preprint). nLab's "allegedly a few minor analytically incorrect points" keeps "allegedly" (discard anyway).
- **Magnitude:** Leinster's name for the Euler characteristic once generalised to enriched categories ("Rebaptizing Euler characteristic as 'magnitude'"); for ordinary categories the two coincide.
- **Effective number:** the ecologists' standard term (MacArthur, Buzas and Gibson, Whittaker before Jost); Jost argued only effective numbers should be used.
- **Havrda and Charvát:** Leinster's hedge stays ("seem to have first appeared"); report as his account.
- **Lawvere's Moscow "Markov category":** "a very similar category, called the Markov category" (2025, p. 7): not "unrelated"; do not conflate with Fritz's.
- **Diversity:** magnitude connects to *maximum* diversity of the similarity-sensitive generalisations of the Hill numbers, "in important families of cases".
- **Entropy theorems:** "up to a constant multiple" (c(H(p) − H(q)); "a scalar multiple of this relative entropy").
- **Bradley and Vigneaux:** the distance is d(x, y) = −ln π(y|x) between strings; the next-token distributions enter the result.
- **Discard list adds:** the Giry–intelligence insinuation (Lawvere 2025 p. 7, repeated on nLab); keep Fritz's "apparently" for Čencov.
- **Baudot and Bennequin:** the two phrases are [C] on the MiS preprint page.
- **Plan item 4** had magnitude backwards ("a categorical measure built from entropies"): magnitude is a general size invariant; only in the Bradley–Vigneaux case does it come out as a sum of entropies.
