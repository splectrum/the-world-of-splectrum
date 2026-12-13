# Category theory and large language models — research note

Research note, 2026-12-13. Question: what does the category-theoretic literature on language models and deep learning say, through late 2026, and how does it stand against a set of working ideas about concepts, naming and compression?

**Marks.**
- **[C]** checked against a source that was opened in this round, source named by S-number (list at the end). **[C, S3]** means: checked against the arXiv listing (title, authors, abstract) as mirrored word for word in S3. That is abstract level only; the body of the paper was not opened.
- **[U]** unverified: memory, a search summary, or a source that could not be opened. Nothing marked [U] should back a page before it is opened.
- A sentence starting "Reading:" is this note's own inference, not a source's statement.

**Access in this round.** The network allowed only two useful hosts: raw.githubusercontent.com and en.wikipedia.org. Refused when tried: arxiv.org (and its export and ar5iv mirrors), www.ams.org, golem.ph.utexas.edu (the n-Category Café), ncatlab.org, www.math3ma.com, www.semanticscholar.org and openreview.net. After those refusals no further hosts were tried, so journal, university and conference sites count as not reached, not as refused. The Notices article was read in full from the copy John Terilla serves on his own site. Almost every other primary paper is known here only from its abstract or from search summaries. The blocked list at the end is long for that reason.

---

## Introduction

**The baseline.** [U, not opened in this round] Bradley, Terilla and Vlassopoulos (2021, *La Matematica* 2022) treat language as a category whose objects are texts, with one arrow from text x to text y carrying a number in [0, 1]: the probability that y extends x. The meaning of a text is its "representable copresheaf": the whole weighted profile of what it continues into. The category is thin (at most one arrow between two texts), and nothing in it sits above level one (no arrows between arrows).

**The working ideas tested here.**
1. An algorithm (a practice, a "language game") appears, and concepts are its participants.
2. Concept sets are the quasi-static unit: what changes, when something changes, is a whole set.
3. Knowledge is information that already carries meaning; understanding is the algorithm.
4. A concept may live before it is named, as a non-representable copresheaf (a combination of profiles that no actual text has); naming makes it representable.
5. Compression (minimum description length) explains why a new concept set wins suddenly.

A further standing interest: whether any of this literature goes above level one (comparisons between subjects, translations between translations).

**Summary.**
- The Bradley–Terilla line has moved, since 2024, from "meaning is the profile" to "structure is the nucleus": the set of formal concepts cut out of the free completion by the data. Its 2026 work is by Gastaldi, Jarvis, Seiller and Terilla, without Bradley, and identifies nucleus elements with "types" in the sense of linear logic.
- The presheaf category is the free cocompletion, and the Notices article says so, with a warning: a free construction "can't immediately reveal much about the underlying object". Unnamed concepts appear in the line in two places (the "capital city" vector; formal concepts), but naming is nowhere treated as a formal step.
- Nothing in the Bradley–Terilla line goes above level one. Other work does, in the formal sense: categorical deep learning (a 2-category of parametric maps), causal abstraction as natural transformations, metaphor as a natural transformation, a schema-learning framework calling itself n-categorical, and Mahadevan's homotopy drafts. None of it is about subjects comparing meanings.
- The closest literature to "a new concept set wins" is not about language models' insides but about discovery agents: three 2026 preprints formalise regime change with Kan extensions or sheaves, and one uses a minimum-description-length gate.
- No categorical account of minimum description length or of library learning was found. Compression explains sudden generalisation ("grokking") in non-categorical work.

---

## 1. The Bradley–Terilla line after 2021

### 1.1 The Notices article (2024)

Tai-Danae Bradley, Juan Luis Gastaldi and John Terilla, "The Structure of Meaning in Language: Parallel Narratives in Linear Algebra and Category Theory", *Notices of the AMS* 71(2), February 2024, pp. 174–185 [C, S1, read in full].

- **Aim.** The article is about how language modelling "can be understood, with the aid of categorical thinking, as a process that extracts structural features of language from purely syntactical input". It includes "a section that argues that the mathematics in these pages rebut some widely accepted ideas in contemporary linguistic thought and support a return to a structuralist approach to language" [C, S1 p. 174].
- **The move.** Replace a thing X by "functions on X". For a set of words, that gives a vector space; for a category, its presheaves (all ways of assigning data to objects compatibly with the arrows). The original sits inside the new space through the Yoneda embedding, as the "representable" presheaves, which play the part of basis vectors: "every presheaf ... is a colimit of representables" [C, S1 p. 175].
- **Free, and therefore empty until data comes in.** "replacing an object by a free construction on that object can't immediately reveal much about the underlying object. Whether it's the free vector space on a finite set X resulting in k^X or the free cocompletion of a category C resulting in Set^(C^op), the structures one obtains are free and employ the underlying object as little more than an indexing set" [C, S1 p. 176]. Things become interesting only when a matrix (for vectors) or a profunctor (for categories) is brought in: a table saying how much each word goes with each context.
- **Word embeddings are a factorised table.** The embedding algorithm was shown to factorise a word-by-context matrix of co-occurrence statistics; "neural embeddings are just low-dimensional approximations to the columns of M", so their properties "are less the consequence of some magical attribute of neural models than the algebraic structure underlying linguistic data found in corpora of text" [C, S1 p. 178, citing Levy and Goldberg 2014].
- **The categorical parallel: the nucleus.** A table between two categories is a profunctor. It induces a pair of maps back and forth between presheaves on one side and copresheaves on the other, the Isbell adjunction. "Objects that are fixed up to isomorphism under the composite functors ... are called the nuclei of the profunctor f and are analogous to the left and right singular vectors of a matrix." "In the context of linguistics, this is significant because the nuclei are like abstract units and the categorical limits and colimits provide ways to manipulate those abstract units" [C, S1 p. 179].
- **Formal concept analysis is the simplest case.** With truth values (0 or 1) in place of sets, the table is a relation between objects and attributes, and the fixed points "are known as formal concepts": pairs (A, B) where A is every object having all attributes in B and B is every attribute shared by all of A. They form a complete lattice [C, S1 p. 179, citing Ganter and Wille 1999]. In plain terms: a formal concept is a class together with what its members have in common, each determining the other.
- **Worked on real text.** From Wikipedia characters and the 1000 most frequent words of the British National Corpus, with nothing but left-and-right context counts, the lattices separate vowels, consonants and digits, and classes such as {could, did, do} [C, S1 pp. 180–183, figures 4 and 6]. Only the top and bottom nodes are labelled; the classes are found, not named.
- **Against Bender and Koller.** The view that models with access to form alone "do not and can not have any relation to meaning" rests on meaning as "the relation between a linguistic form and communicative intent" (quoted from Bender and Koller 2020, p. 5185). The authors answer that "the mathematics presented here supports the idea that meaning is inseparable from the multiple formal dimensions inherent in text data", and place this with Saussure: "both form and meaning, signifier and signified, are simultaneously determined by common structural features". Their limit on the claim: "if meaning is at stake in the analysis of syntactic objects, it is entirely due to structural features reflected in linguistic form" [C, S1 pp. 181–183]. This is the headline dispute of the line, and they take a side in it.
- **Their own criticism of neural models.** "current neural language models fall short since they do not reveal the structural features that are necessarily at work as they perform their tasks" [C, S1 p. 183].
- **Programme.** Enrich over the reals or [0, 1] instead of {0, 1} and study the nucleus directly: "formal concepts intricately modulated by real numbers". "This idea has been around in certain mathematical circles for about a decade", citing Pavlovic 2012 and 2021, Willerton 2013, Elliott 2017, Bradley 2020 and the 2021 paper [C, S1 p. 184]. An open problem they name: no theory of "sequences of compatible nuclei" exists (the analogue of a tensor train), though that "could be the right way to understand how multi-layered semantic structures emerge from syntactical ones" [C, S1 p. 184].
- **On DisCoCat.** Such models "may also be thought of as a passage from syntax to semantics, though they rely heavily on a choice of grammar" [C, S1 p. 184].
- **Levels.** Reading: the article works with categories enriched over truth values or real numbers and with one adjunction between them. Nothing in it is above level one [C that no such structure appears, S1 read in full].

### 1.2 The 2026 continuation: types in the nucleus

- Terilla's own list of papers gives two 2026 preprints with J.-L. Gastaldi, S. Jarvis and T. Seiller: "A calculus of types in Isbell nuclei" (arXiv 2606.03369) and "Projective metric geometry of tropical nuclei: gap matrices, event loci, and order chambers" (arXiv 2601.07900); also "The foundations of tokenization: statistical and computational concerns" (with Gastaldi and others, ICLR 2025, arXiv 2407.11606) [C, S2].
- His PhD students include Samantha Jarvis (2025), "A Novel Closed Monoidal Structure on the Nucleus of a Profunctor", Tyler Bryson (2023), "An Explicit Construction of Sheaves in Context", and Tai-Danae Bradley (2020), "At the Interface of Algebra and Statistics" [C, S2].
- [U, search summaries] The types paper argues that two constructions from different traditions give the same "types": closure under orthogonality in linear-logic realisability, and the Isbell nucleus in enriched duality. From an "execution" product and a real-valued measurement it derives a non-commutative Lambek calculus, "derived ... rather than imposed". If that holds, the grammar formalism Lambek wrote down in 1958 comes out of the statistics, which would close the gap between this line and the grammar-first tradition.
- [U, search summary] A Dagstuhl research meeting, "Mathematical Foundations of ML Language Models through Structural Geometric Typing", is listed for 4–8 January 2027; its description says the types are "the elements of a profunctor nucleus".
- [C, S3 2026-08-29] Seiller also appears in Maeda, Seiller and Oseki, "Compositional Generalization via Structural Identification in a Category-Theoretic Framework" (arXiv 2608.26465): "Sentences are represented as functors from syntactic addresses to lexical tokens, and selective collapses induce Kan extensions that propagate observed associations." [U] Search lists it at NeurIPS 2026.
- Bradley is not an author of the 2026 papers [C, S2]. [U] No 2026 paper by her was found by search.

### 1.3 Magnitude (Bradley and Vigneaux, 2025)

- Listed as arXiv 2501.06662 [C, S4, title and number only].
- [U, search summary of the abstract] *Theory and Applications of Categories* 44 (2025), no. 37, pp. 1256–1281. It builds the [0, 1]-enriched category from a language model's next-token probabilities and computes its magnitude (a general measure of the "size" of an enriched category). The magnitude function is a sum over prompts of Tsallis entropies of the next-token distributions plus a count of outputs; its derivative recovers a sum of Shannon entropies; it is also expressed as an Euler characteristic of magnitude homology.
- Levels: [U] still one thin enriched category per model.
- [C, S3 2026-06-23] One 2026 preprint applies magnitude homology to drift in an AI agent's behaviour (Tanner, arXiv 2606.21843) and reports that its own drift experiment "was subsequently found to reflect repetitive-padding artifacts". Fringe; noted only as uptake.

### 1.4 Gaubert and Vlassopoulos (2024)

- [U, search summary of the abstract] "Directed Metric Structures arising in Large Language Models", arXiv 2405.12264. Taking minus the logarithm turns the probabilities into a directed distance between texts. Texts embed (by the Yoneda embedding) as generators of special extremal rays of a polyhedron P(L), which is the (min, +) "tropical" span of those generators; P(L) is the lattice closure of a version of the Isbell completion. Reading: this is the geometric form of the same picture. The actual texts are corner points; the space they span contains everything else.

### 1.5 Earlier pieces

- Bradley's thesis (CUNY 2020) and Bradley and Vlassopoulos, "Language Modeling with Reduced Densities" (*Compositionality* 3, 2021) are cited in the Notices article as part of the nucleus programme [C, S1 references, thesis only]. [U] The thesis is reported to take its "initial inspiration" from formal concept analysis and to ask how far eigenvectors of reduced density operators capture "concepts"; the 2021 paper models entailment by an order on density operators.
- [U, search summaries] Simon Willerton's n-Category Café posts (August and September 2013) present the nucleus of a profunctor as categorified linear algebra and the concept lattice as "the nucleus of the relation", crediting Dusko Pavlovic's "Quantitative concept analysis" (2012).
- Isbell duality "is a fundamental construction of enriched category theory formally introduced by William Lawvere in 1986" [C, S7 "Isbell duality"].
- Formal concept analysis: "The term was introduced by Rudolf Wille in 1981"; a formal concept is a pair (A, B) of extent and intent as above; the concepts of a context form a complete lattice [C, S7 "Formal concept analysis"].

### 1.6 Gastaldi's structuralist reading

- [U, search summaries] Gastaldi, "Why Can Computers Understand Natural Language? The Structuralist Image of Language Behind Word Embeddings", *Philosophy & Technology* (2020/21): traces word embeddings through Harris's distributionalism to Saussure and Hjelmslev. Gastaldi and Pellissier, "The calculus of language: explicit representation of emergent linguistic structure through type-theoretical paradigms", *Interdisciplinary Science Reviews* 46(4), 2021: a simplified "structuralist hypothesis", with paradigms (classes of mutually substitutable units) derived from a corpus and read as types.
- The Notices article carries the same reading into the joint work: the structuralist "commutation test" ("substituting 'it' by 'they' requires substituting 'is' by 'are' in the same context") "is neatly addressed by the mathematical approach presented here" [C, S1 pp. 182–183].
- Word test: "structuralist" is the authors' own word for their position [C, S1]. "Formal concept" is Wille's term of art, not a claim about concepts in the mind.

### 1.7 The 2025 "categorical homotopy" paper

Sridhar Mahadevan, "A Rose by Any Other Name Would Smell as Sweet: Categorical Homotopy Theory for Large Language Models", arXiv 2508.10018, 26 pages [C, S3 2025-08-15].

- The problem: paraphrases such as "Charles Darwin wrote" and "Charles Darwin is the author of" should give the same next-token probabilities "but usually do not". In "an LLM Markov category" each rephrasing "generates a non-isomorphic arrow". The remedy: "we use categorical homotopy techniques to capture 'weak equivalences' in an LLM Markov category". The paper calls itself "a detailed overview of application of categorical homotopy to LLMs, from higher algebraic K-theory to model categories" [C, S3].
- arXiv attaches an "admin note: text overlap with arXiv:2402.18732" [C, S3]; [U] that number is reported to be the author's own 2024 paper on categorical foundations of generative AI.
- **Does it go above level one?** In the formal sense, yes: homotopy theory is the mathematics of when two things count as the same without being equal, and that needs arrows between arrows. [U, search summaries] The body is reported to build simplicial structure through the nerve and to claim that LLM Markov categories define model categories. But the equivalences it introduces are between paraphrases inside one model. It is not a comparison between subjects or between languages, and it is a draft "overview", not a worked result.
- Same author, same month: "Topos Theory for Generative AI and LLMs" (arXiv 2508.08293) claims "the category of LLMs, viewed as functions, forms a topos" and proposes architectures from pullbacks, pushouts and the like [C, S3 2025-08-13]. Both are single-author drafts.

### 1.8 Evidence for the profile picture from outside the line

- Liu, Trager, Achille, Perera, Zancato and Soatto, "Meaning Representations from Trajectories in Autoregressive Models" [C, S8, title and authors]. [U, search summary] ICLR 2024; represents the meaning of a text by the distribution over its continuations and reports that this handles asymmetric relations such as entailment. The magnitude paper is reported to cite it as experimental support.
- Lu and others, "The Indra Representation Hypothesis for Multimodal Alignment" (arXiv 2604.04496): representations of separately trained models "are converging to implicitly reflect a shared relational structure underlying reality". "We formalize this hypothesis using the V-enriched Yoneda embedding from category theory, defining the Indra representation as a relational profile of each sample with respect to others. This formulation is shown to be unique, complete, and structure-preserving under a given cost function." Tested across vision, language and audio models [C, S3 2026-04-07]. Reading: this is the Yoneda profile used to compare different holders (different models), which the Bradley–Terilla line does not do. It is an engineering paper in computer vision, not a theory of meaning.

---

## 2. The specific check: free completion, non-representable meanings, naming

**Is the copresheaf category the free completion of the syntax category?**
- For ordinary categories, yes, and the line says so: "the free cocompletion of a category C resulting in Set^(C^op)" [C, S1 p. 176]. Independently: "The density theorem states that every presheaf is a colimit of representable presheaves"; the presheaf category "is called the colimit completion of C" because any functor from C into a category with colimits extends through it uniquely [C, S7 "Presheaf (category theory)"].
- In plain terms: the presheaf category adds to the original every formal combination ("gluing") of its objects and nothing else. It is to a category what the space of all weighted sums is to a set of basis vectors.
- For the 2021 paper's case there are two adjustments. The values are numbers in [0, 1] rather than sets, and the article says that with a suitable base "most everything ... goes over nearly word-for-word" [C, S1 p. 175]. And the 2021 paper uses copresheaves (profiles of what a text goes on to), which by standard theory form the free cocompletion of the reversed category; equivalently, read backwards, the free completion of the syntax category [U, standard enriched category theory, from memory: Kelly 1982].
- [U] Whether the 2021 paper itself uses the words "free cocompletion" was not checked; arXiv was blocked. A search summary quotes its definition: "We say a copresheaf f : C → [0, 1] is representable if f = h_x for some x ∈ C."

**Does the line discuss non-representable meanings?**
- Yes, as building material, not as a topic. In the article's toy case the combination of two objects "does not exist in the category X, but the coproduct ... of the representable functors ... does exist in the category of presheaves" [C, S1 p. 175]. [U, search summaries] The 2021 paper and Bradley's blog build "red or blue" as the union of two profiles, and a talk slide states that every copresheaf is a colimit of representables.
- The clearest statement is in the vector-space half of the article: "Subtracting the vector for Germany from the vector for Berlin does not result in a vector that corresponds to any dictionary word. Rather, the difference of these vectors is more like the concept of a 'capital city', not to be confused with the vector for the word capital, which is located elsewhere in the meaning space" [C, S1 p. 177]. A concept with a place in the space and no word at that place.
- The nucleus is the article's second, sharper answer. The free completion contains every combination; the nucleus keeps only the combinations the data forces (the fixed points). Those are the "abstract units" [C, S1 p. 179]. Reading: on this account an unnamed concept is not any non-representable profile whatever. It is an element of the nucleus that is not the profile of a single word.
- In the standard diagram of a concept lattice, "Circles represent formal concepts" and "Each object and attribute name is used as a label exactly once" [C, S7 "Formal concept analysis"]. Reading: the circles that carry no label are exactly the concepts that are not any one object's or attribute's own.

**Does it discuss concepts forming, or being named?**
- Forming: only statically. The lattice is computed from a fixed corpus; nothing in the article describes a concept coming into being over time [C, S1 read in full].
- Naming: not in this line [C for S1; U for the rest]. Two papers from the formal-concept-analysis side come close:
  - Xiong and Staab, "From Tokens to Lattices: Emergent Lattice Structures in Language Models" (ICLR 2025, arXiv 2504.08778): a masked language model's training objective "implicitly learns a formal context"; the framework "does not rely on human-defined concepts and allows for discovering 'latent' concepts that extend beyond human definitions" [C, S3 2025-04-15]. [U] A 2026 follow-up by Xiong, "The Lattice Representation Hypothesis of Large Language Models" (arXiv 2603.01227), is reported.
  - Gutierrez, Huchard, Martin, Miralles and Prince, "A Variability-Based Framework for Interpretable Naming in Formal and Relational Concept Analysis" (arXiv 2606.08477): formal concepts "are often identified by technical labels"; "Assigning meaningful names to such concepts is therefore a key issue"; they propose LLM-assisted naming and note that "naming variability can reveal interpretation choices" [C, S3 2026-06-09]. Naming here is a separate, later, underdetermined step.

---

## 3. Other categorical approaches to language models and deep learning

### 3.1 Categorical deep learning

- Gavranović, Lessard, Dudzik, von Glehn, Araújo and Veličković, "Position: Categorical Deep Learning is an Algebraic Theory of All Architectures", arXiv 2402.15332 [C, S4, title and number]. [U, search summaries] ICML 2024 (PMLR 235); first posted as "Categorical Deep Learning: An Algebraic Theory of Architectures", so the two titles are one paper. It proposes "the universal algebra of monads valued in a 2-category of parametric maps" as one theory covering both the constraints a network must satisfy (symmetries) and its implementation, recovering geometric deep learning and recurrent networks.
- Levels: [U] the 2-category is real. A map is a function with parameters; an arrow between two such maps is a change of parameters (which is how shared weights are expressed). So this work is formally at level two. It is about architectures, not meanings.
- Background on the same list: Fong, Spivak and Tuyéras, "Backprop as Functor" (arXiv 1711.10455); Cruttwell, Gavranović, Ghani, Wilson and Zanasi, "Categorical Foundations of Gradient-Based Learning" (arXiv 2103.01931); Gavranović's thesis (arXiv 2403.13001); "Graph Neural Networks are Dynamic Programmers" (arXiv 2203.15544); a 2026 entry, "Coalgebras for categorical deep learning: Representability and universal approximation" (arXiv 2603.03227) [C, S4, titles]. [U] Backprop as Functor (LICS 2019) shows gradient descent is a structure-preserving map from parametrised functions to learners; the 2021 paper recasts this with lenses (two-way maps: a forward pass and a backward update).
- [U, search summaries] Symbolica, the company founded by George Morgan to build on this, raised about $31M in 2024. John Baez's "Category Theorists in AI" (February 2025) reports that disagreements "took their toll" and that the category theorists left; the same post calls the UK agency ARIA's Safeguarded AI programme the main meeting point of AI and category theory, funding a Topos Institute project on "double categorical systems theory".
- Diagrams of transformers: "On the Anatomy of Attention" (arXiv 2407.02423) [C, S4, title]; [U] Abbott and Zardini, "Weaves, Wires, and Morphisms" (arXiv 2604.07242, April 2026).

### 3.2 DisCoCat, DisCoCirc, lambeq

- lambeq 0.5.0 is the newest release in the documentation's release notes. It adds "A new experimental ... discocirc module that contains an efficient ... DisCoCircReader and all the required functionality for converting long texts and entire multi-paged documents into quantum circuits", a tree form of pregroup diagrams, and a "Frame" structure used in DisCoCirc diagrams [C, S5]. [U] Released 15 May 2025.
- Krawchuk, Khatri, Ortega and Kartsaklis, "Efficient Generation of Parameterised Quantum Circuits from Large Texts" (arXiv 2505.13208): texts "up to 6410 words", released "as part of ... lambeq Gen II" [C, S3 2025-05-20].
- Duneau, "Towards a Comparative Framework for Compositional AI Models" (arXiv 2507.02940): defines compositional generalisation and compositional interpretability "in a framework-agnostic way using the language of category theory"; quantum and classical DisCoCirc models "score within 5% of one another" on two tests and differ "by at least 10%" on systematicity [C, S3 2025-07-08]. A modest result, honestly reported.
- Tull, Lorenz and Clark (Quantinuum), "Towards Compositional Interpretability", extended abstract, ACT 2024: "a categorical framework for XAI" describing models, transformers included, as string diagrams; models with "rich interpretable categorical structure" are called "compositionally interpretable"; it separates "when a model as such is interpretable rather than just affords (approximate) explanations of particular outcomes" [C, S6]. [U] Full paper arXiv 2406.17583, with Khan and Coecke as further authors.
- Bob Coecke "was Chief Scientist at quantum computing company Quantinuum, until 2025 and founded a startup called Relational Intelligence in 2026" [C, S7 "Bob Coecke", as Wikipedia states it; no independent source found, and a search did not confirm the company].
- [U] Experiments on Quantinuum's trapped-ion hardware (arXiv 2409.08777) report compositional generalisation on a toy question-answering task.

### 3.3 Sheaves

- [U, search summaries] Lo, Sadrzadeh and Mansfield, "Quantum-Like Contextuality in Large Language Models" (arXiv 2412.16806): a sheaf-theoretic test for contextuality applied to BERT. Grant and Wang, "Gluing Local Contexts into Global Meaning: A Sheaf-Theoretic Decomposition of Transformer Representations" (arXiv 2603.00824; listed at NeurIPS 2026): splits activations into a part that is stable across paraphrases and a part that depends on context.
- "Circuit and sheaf discovery" is now a named method in interpretability. Chen and others (ICML 2026, arXiv 2605.12671) argue against its usual assumption: "a single LLM task can instead be supported by multiple, structurally distinct circuits or sheaves"; "mechanistic explanations in LLMs are inherently non-canonical" [C, S3 2026-05-14].
- Most 2025–26 "sheaf" papers are sheaf neural networks for graphs, not theories of language [C, S3 sweep].

### 3.4 Toposes

- [U, search summaries] Villani and McBurney, "The Topos of Transformer Networks" (arXiv 2403.18415): ReLU networks sit in a pretopos, transformers in a topos, hence "higher-order" reasoning. The arXiv listing is reported as withdrawn at v3. Not usable.
- [U] Belfiore and Bennequin, "Topos and Stacks of Deep Neural Networks" (arXiv 2106.14587): every network as an object of a Grothendieck topos; a survey of the area is Jia, Peng, Yang and Chen (arXiv 2408.14014; *Axioms* 2025).
- Mahadevan's topos paper: section 1.7.

### 3.5 Other treatments of language models

- Floridi, Jia and Tohmé, "A Categorical Analysis of Large Language Models and Why LLMs Circumvent the Symbol Grounding Problem" (arXiv 2512.09117): "a formal, categorical framework for analysing how humans and large language models (LLMs) transform content into truth-evaluated propositions about a state space of possible worlds W, in order to argue that LLMs do not solve but circumvent the symbol grounding problem" [C, S3 2025-12-11]. [U] It works in the category of relations and is reported to say that models get around grounding by using content humans have already grounded.
- Bottman and Richardson, "Operads for compositional reasoning in LLMs" (arXiv 2606.13634): "operations correspond to question templates and composition corresponds to substitution of sub-answers", and "QA models can be interpreted as algebras" over this operad. The companion paper finds that agreement between a direct answer and a composed one is "strongly correlated with accuracy" across twelve models [C, S3 2026-06-12].
- In-context learning: [U, search summaries] de Wynter and others, "On Meta-Prompting" (arXiv 2312.06562), use functors and natural transformations to relate tasks and prompts; Yuan, "On the Power of Foundation Models" (ICML 2023): with prompt tuning a model can solve a task "if and only if the task is representable in the category defined by the pretext task".
- Generative linguistics has its own algebraic programme: [U] Marcolli, Chomsky and Berwick, *Mathematical Structure of Syntactic Merge* (MIT Press, 2025), with Hopf algebras and operads. It is grammar-first and not about language models.

---

## 4. Algorithms appearing, abstraction, library learning, compression

**Regime change in discovery agents (2026).** The closest material found. All three are preprints known here from abstracts.
- Wang and Buehler, "Self-Revising Discovery Systems for Science: A Categorical Framework for Agentic Artificial Intelligence" (arXiv 2606.01444). "Scientific discovery is not only answer generation but revision of the representational regime". In a fixed regime with schema category S_b, "the system state is a copresheaf". "Discovery is instead a verified regime transition u: S_b -> S_b': old artifacts are preserved, transported by the left Kan extension ..., and compared with the post-transition state to identify residual content beyond functorial transport. This separates retrieval, search, and discovery without subjective novelty." In one of two systems "a protein-mechanics world model is revised under a Minimum Description Length gate" [C, S3 2026-06-02].
- Shi, Li and Hernández-Lobato, "When the Canonical Completion Is Wrong: Formalizing and Measuring the Jump in Large Language Models" (arXiv 2608.26187). The "jump" is "the abductive leap from evidence to a new system of axioms". "The canonical completion is given by the left and right Kan extensions and is also what models produce without constraints, so it serves as the default." A jump instance is one where the correct completion "differs from the canonical completion". In 248 trials, models abandoned the default every time; "If the disputed incapacity is real, it lies in generating the constraints or inventing the framework" [C, S3 2026-08-29].
- Olivieri and Hernández, "Sheaf-Theoretic Transport and Obstruction for Detecting Scientific Theory Shift in AI Agents" (arXiv 2605.14033). An agent "must detect whether an existing representational framework remains transportable into a new regime, or whether its language has become locally-to-globally obstructed and must be extended"; the benchmark separates "deformation within a source language from extension of that language"; "representational cost" is one of the obstruction measures. Stated limit: "The aim is not to reconstruct historical paradigm shifts" [C, S3 2026-05-16].
- In plain terms: a Kan extension is the best carrying-over of old content along a change of framework, using nothing new. These papers define novelty as what is left when that carrying-over has been done.

**Abstraction as an arrow between arrows.** [U, search summaries] Englberger and Dhami, "Causal Abstractions, Categorically Unified" (arXiv 2510.05033; listed at NeurIPS 2026), define a causal abstraction as a natural transformation between functors and say that interpretability methods such as sparse autoencoders fit the framework. Lorenz and Tull, "Causal and Compositional Abstraction" (arXiv 2602.16612), likewise. Earlier: Rischel and Weichwald.

**What an algorithm is.** [U, search summary] Yanofsky, "Towards a Definition of an Algorithm" (arXiv math/0602053): an algorithm is an equivalence class of programs, and algorithms, unlike programs, form a category. A critic (Blass, Dershowitz and Gurevich, "When are two algorithms the same?", arXiv 0811.0811) holds that this yields pleasant category theory but not the notion asked for.

**Library learning.** Not categorical. Library learning is the discovery of reusable sub-programs chosen to compress what has been written so far [U, search summary; DreamCoder, Stitch, babble]. Zhao, Sansone, Kryven and Zhao, "Online library learning in human visual puzzle solving" (arXiv 2603.23244): people "form efficient reusable abstractions"; early on they "created many helpers, favouring completeness over efficiency"; "raw program length predicts failure but not effort" [C, S3 2026-03-25].

**Minimum description length and suddenness.** Not categorical.
- "Minimum description length (MDL) is a model selection principle where the shortest description of the data is judged to be the best model" [C, S7 "Minimum description length"].
- Grokking is "a phenomenon ... where a model abruptly transitions from overfitting ... to generalizing"; "recent work has shown that grokking may be due to a complexity phase transition in the model during training" [C, S7 "Grokking (machine learning)"]. [U] The work meant is DeMoss and others, "The Complexity Dynamics of Grokking" (arXiv 2412.09810), which tracks a compression-based complexity measure falling as generalisation arrives.
- Zhang, Shen, Xiong and Dong (arXiv 2603.29262): grokking "originates from a spontaneous simplification of internal model structures governed by the principle of parsimony" [C, S3 2026-04-01]. A competing account without compression: Khanh and others (arXiv 2603.13331), a "norm-driven representational phase transition" [C, S3 2026-03-17].
- Wikipedia also records the caution that "the process of learning the general solution may be gradual, even though the transition to the general solution occurs more suddenly later" (attributed to Neel Nanda) [C, S7].
- No categorical formulation of MDL or of Kolmogorov complexity was found [U, absence in the searches and in the S3 sweep]. The nearest bridges are entropy-side: the magnitude paper (section 1.3) and "Markov Categories and Entropy" (arXiv 2212.11719) [C, S4, title only].

**Concept formation, older categorical work.** [U, search summaries and memory] Ehresmann and Vanbremeersch's Memory Evolutive Systems model the emergence of a new higher-order component as "complexification": a pattern of linked components that has no colimit is given one. Healy and Caudell model a concept hierarchy as a category with functors into a neural category. Fuyama, Saigo and Takahashi's "theory of indeterminate natural transformation" (*Biosystems* 2020) takes the meaning of A to be the arrows out of A (its coslice category) and models metaphor as building a natural transformation between two such structures; a 2026 implementation exists (arXiv 2604.10035) [C, S3 2026-04-14, for the 2026 paper's existence and aim].

**A level-climbing framework.** De los Riscos, Corbacho and Arbib, "Towards Schema-based Learning from a Category-Theoretic Perspective" (arXiv 2604.10589, a 43-page working paper), build Arbib's schema theory in four levels and state: "the framework forms a weak hierarchical n-categorical structure linking schema semantics, cognition, embodiment, architectural abstraction, and world-level interaction" [C, S3 2026-04-14]. Programmatic; no results reported in the abstract.

---

## 5. Where it meets the working ideas

**Idea 1. An algorithm appears; concepts are its participants. Largely untouched; one structural match.**
- No source found frames concepts as participants of an algorithm or practice.
- The nearest structures: in DisCoCirc a text is a circuit and the entities it speaks of are the wires that run through it and are updated by it [U, memory of Coecke 2019]; in the questions operad, operations are templates and models are algebras over them [C, S3]; in the Notices article each class of units comes "associated to an explicit dual set of contexts" with which it "can be freely composed" [C, S1 p. 181]. Reading: the last is the closest. A formal concept is never a class alone; it is a class paired with the contexts it takes part in.
- Yanofsky's algorithm-as-equivalence-class [U] is about sameness of algorithms, not their appearing.

**Idea 2. Concept sets are the quasi-static unit. Supported in structure, from two directions.**
- The concept lattice is a property of the whole table. Change the table and the lattice changes as a whole; a concept has no existence outside it [C, S1; S7].
- The 2026 discovery papers separate work inside a fixed regime from a change of regime, and treat the second as the real event: "revision of the representational regime" (Wang and Buehler); "a new system of axioms" (Shi and others); "extension of that language" (Olivieri and Hernández) [C, S3].
- Not supported: "quasi-static" as a claim about how language models or speakers actually behave over time. Nothing found measures that.

**Idea 3. Knowledge is information that already carries meaning; understanding is the algorithm. Untouched as stated; two partial contacts.**
- Floridi, Jia and Tohmé: models "do not solve but circumvent the symbol grounding problem" [C, S3]; [U] by using content humans have already grounded. That is close to the first half.
- Bradley, Gastaldi and Terilla: neural models "do not reveal the structural features that are necessarily at work as they perform their tasks" [C, S1]. The structure is in the data and is used, not exhibited. That bears on the second half without stating it.
- Against the first half, the Bender–Koller position (meaning requires communicative intent, so form alone carries none) is the standing counter-view, and the article's answer to it is a claim, not a settled result [C, S1].

**Idea 4. A concept may live unnamed as a non-representable copresheaf; naming makes it representable. Half supported, half open, with one correction and one complication.**
- Supported: unnamed concepts exist in the formalism and in the data. The "capital city" difference vector; formal concepts with no label; "latent" concepts "beyond human definitions" [C, S1; S7; S3].
- Correction from the literature: being a non-representable copresheaf is too cheap. The copresheaf category is the free completion, so every combination of profiles is in it, live or not. The line's own answer to "which combinations are real" is the nucleus: the combinations closed under the back-and-forth with the data [C, S1]. The working idea is better stated as: an unnamed concept is a nucleus element that no single text represents.
- Complication: the article says the "capital city" concept is "not to be confused with the vector for the word capital, which is located elsewhere" [C, S1 p. 177]. A word that exists for a concept does not sit where the concept sits; it has its own profile of uses. So naming, on this evidence, does not simply make the concept representable. At best it adds a new text whose profile then drifts towards or away from the concept.
- Open: naming as a formal operation (adjoining a new object whose profile is the given one) appears nowhere in the sources opened. Reading: it is a legitimate construction, and by the Yoneda lemma the new object's meaning would be exactly that profile. The nearest published moves are complexification in Memory Evolutive Systems [U] and the regime transition of Wang and Buehler [C, S3], where what the old schema cannot carry shows up as "residual content". The naming paper (Gutierrez and others) treats naming as later and underdetermined [C, S3].
- One example worth checking at source: [U] the 2021 paper is reported to build a gender-neutral pronoun as the combination of the profiles of "he" and "she". If so, it is a case of the profile existing before a settled word does.

**Idea 5. Compression explains why a new concept set wins suddenly. Supported outside category theory; inside it, only as an analogy and a gate.**
- Outside: compression-based accounts of sudden generalisation exist and are contested by norm-based ones; suddenness itself may be partly an artefact of what is measured [C, S7; S3; U for DeMoss].
- Inside the Bradley–Terilla line: embeddings are optimal low-rank approximations (a compression), and the nucleus is presented as the categorical counterpart of that factorisation [C, S1]. Reading: so the concept lattice sits where compression sits in the linear story. But the article gives no measure of description length for a lattice and no dynamics.
- Inside the discovery papers: MDL is used as the acceptance test for a regime change (Wang and Buehler), and "representational cost" as one obstruction measure (Olivieri and Hernández) [C, S3]. Compression decides; it is not derived from the categorical structure.
- Contradicted: nothing.

**Levels above one.**
- Bradley–Terilla line, including the 2026 papers: not above one [C for S1; U for the rest].
- Above one in the formal sense, none about subjects: categorical deep learning's 2-category [U]; abstraction as natural transformation [U]; metaphor as natural transformation [U]; the schema-learning "n-categorical structure" [C, S3]; Mahadevan's weak equivalences [C, S3]; ARIA's double-categorical systems theory [U].
- Comparison between holders of profiles, at level one: the Indra paper compares Yoneda profiles across models and modalities [C, S3]. No source found treats the comparison itself as an object with comparisons of its own.

---

## 6. Who and where

- **Tai-Danae Bradley.** "research mathematician at SandboxAQ and a visiting faculty member at The Master's University" (February 2024) [C, S1]. PhD 2020 under Terilla [C, S2]. The public voice of the line; not on its 2026 papers.
- **John Terilla.** "professor of mathematics at CUNY Queens College and on the Doctoral Faculty at the CUNY Graduate Center" [C, S1]; "Executive Officer of the PhD Program in Mathematics at the CUNY Graduate Center" [C, S2]. The constant author across 2017–2026: reading from S2, the line's continuity runs through him.
- **Juan Luis (Gianni) Gastaldi.** "researcher at ETH Zürich" (2024) [C, S1]. The philosopher of the group; the structuralist reading is his.
- **Thomas Seiller, Samantha Jarvis.** Co-authors of the 2026 nucleus papers [C, S2]. [U] Seiller: CNRS, linear logic.
- **Yiannis Vlassopoulos, Stéphane Gaubert, Juan Pablo Vigneaux.** [U] Co-authors of the 2021, 2024 and 2025 papers; current positions not established.
- **Simon Willerton, Dusko Pavlovic, Jonathan Elliott.** The mathematical sources of the nucleus idea; Elliott's is a 2017 University of Sheffield thesis [C, S1 references]. [U] Willerton at Sheffield, Pavlovic at Hawaii.
- **Sridhar Mahadevan.** [U] Adobe Research and UMass Amherst. Many single-author drafts in 2025–26 [C, S3 sweep].
- **Bruno Gavranović, Paul Lessard; Andrew Dudzik, Tamara von Glehn, João Araújo, Petar Veličković.** Categorical deep learning. [U] The first two formerly at Symbolica, the others at Google DeepMind.
- **Bob Coecke; Sean Tull, Robin Lorenz, Stephen Clark, Dimitri Kartsaklis, Tiffany Duneau.** Coecke left Quantinuum in 2025 [C, S7, as Wikipedia states]; the others publish from Quantinuum, Oxford [C, S6 for the first three].
- **David Spivak, Brendan Fong.** [U] Topos Institute, Berkeley, with a UK branch funded by ARIA.
- **Formal concept analysis and models:** Bo Xiong, Steffen Staab [C, S3]. **Discovery agents:** Markus Buehler (with Fiona Wang); José Miguel Hernández-Lobato (with Dai Shi and Xiaoyu Li) [C, S3; affiliations U].

---

## 7. Open questions

1. Does the 2021 paper call its semantic category a free completion, and how does it treat copresheaves that are not representable? (Sections 3–4 and the conclusion of arXiv 2106.07890.)
2. Is the gender-neutral-pronoun example in the 2021 paper as reported?
3. What exactly does "A calculus of types in Isbell nuclei" prove, and does the Lambek calculus really come out of the data with no grammar put in?
4. Does Mahadevan's paper contain a worked higher structure, or only the proposal? (Sections 6–7.)
5. In categorical deep learning, what do the arrows between parametric maps mean in practice, and has anyone used them to compare two trained models?
6. Can description length be defined for a nucleus or a concept lattice, so that "a new concept set wins" becomes a comparison of two numbers? Is magnitude a candidate? Nothing found.
7. Is there any work where each speaker or model has its own category and the comparison between them is the object of study? Indra is the only lead.
8. The S3 mirror has no data for 8 September to 28 November 2026, and covers only papers listed or cross-listed in cs.CL, cs.AI or cs.CV. Papers in math.CT alone from any date, and all papers from that autumn window, were reachable only by search.
9. Coecke's departure and new company rest on Wikipedia alone.

---

## 8. Blocked sources (for fetching by hand)

Refused when tried: arxiv.org, export.arxiv.org, ar5iv.labs.arxiv.org, www.ams.org, golem.ph.utexas.edu, ncatlab.org, www.math3ma.com, openreview.net, www.semanticscholar.org. Not tried after those refusals: tac.mta.ca, www.dagstuhl.de, academicworks.cuny.edu, proceedings.mlr.press, www.giannigastaldi.com, research-collection.ethz.ch and the journal sites.

**Bradley–Terilla line**
- https://arxiv.org/abs/2106.07890 (questions 1 and 2)
- https://arxiv.org/abs/2606.03369 and https://arxiv.org/abs/2601.07900 (question 3)
- https://academicworks.cuny.edu/gc_etds/6231/ (Jarvis thesis)
- https://www.dagstuhl.de/seminars/seminar-calendar/seminar-details/27013
- https://arxiv.org/abs/2501.06662 and https://tac.mta.ca/tac/volumes/44/37/44-37abs.html
- https://arxiv.org/abs/2405.12264
- https://arxiv.org/abs/2004.05631 and https://arxiv.org/abs/2007.03834
- https://golem.ph.utexas.edu/category/2013/08/the_nucleus_of_a_profunctor_so.html and https://golem.ph.utexas.edu/category/2013/09/formal_concept_analysis.html
- https://www.giannigastaldi.com/assets/pdf/pubs/Gastaldi2021.pdf and https://research-collection.ethz.ch/handle/20.500.11850/511949
- https://www.math3ma.com/blog/language-statistics-category-theory-part-1
- https://arxiv.org/abs/2508.10018 (body; question 4)

**Other strands**
- https://arxiv.org/abs/2402.15332 and https://proceedings.mlr.press/v235/gavranovic24a.html (question 5)
- https://golem.ph.utexas.edu/category/2025/02/category_theorists_in_ai.html
- https://arxiv.org/abs/2406.17583
- https://arxiv.org/abs/2403.18415 (to confirm the withdrawal)
- https://arxiv.org/abs/2412.16806 , https://arxiv.org/abs/2603.00824 , https://arxiv.org/abs/2603.01227
- https://arxiv.org/abs/2510.05033 and https://arxiv.org/abs/2602.16612
- https://arxiv.org/abs/2412.09810
- https://arxiv.org/abs/1801.10542 (the metaphor theory)
- https://arxiv.org/abs/math/0602053 and https://arxiv.org/abs/0811.0811
- Full texts, abstracts only so far: https://arxiv.org/abs/2606.01444 , https://arxiv.org/abs/2608.26187 , https://arxiv.org/abs/2605.14033 , https://arxiv.org/abs/2604.04496 , https://arxiv.org/abs/2504.08778 , https://arxiv.org/abs/2606.08477

---

## 9. Placement proposal (options, not decisions)

What the site holds now: the category-theory subject page names Lambek and DisCoCat in one sentence; the category-theory tools page lists Lambek, DisCoCat and institutions as prior art. Persons present include Lawvere, Grothendieck, Eilenberg, Mac Lane, Saussure, Chomsky, Kuhn and Peirce; subjects include structuralism and semiotics. Formal concept analysis, the Bradley–Terilla line, categorical deep learning, minimum description length and grokking are absent. Two same-surname collisions: the persons section has F. H. Bradley under the plain surname, and "Spivak" on the site is Gayatri Spivak, not David Spivak.

- **Option A: no page; two sentences.** Add the Bradley–Terilla line to the category-theory subject page's linguistics paragraph (neutral: enriched categories of texts, meaning as profile, the nucleus and formal concepts, the structuralist claim and the Bender–Koller counter-position), then let the tools page's prior-art list name it as a third strand. The subject page comes first, since it backs the tools page. Needs question 1 closed.
- **Option B: a line on the structuralism subject page.** The 2024 claim of "a return to a structuralist approach to language", with Bender and Koller as the named opponents. This is a headline dispute and has a named presser on each side.
- **Option C: a subject page for formal concept analysis.** The case: an established field since 1981 with its own founders (Wille, Ganter), which is where "a concept is what its instances share" is mathematics, and which now connects to Lawvere (Isbell duality), to Saussure and to language models. The case against: the site would use one idea from it. It could be a paragraph on the category-theory subject page instead.
- **Option D: person pages.** A collaborative call. The importance case has shifted since the Notices article: the line's 2026 work is Terilla, Gastaldi, Seiller and Jarvis. Bradley remains the one who put the question publicly ("where does meaning live") and the best-known name. If one page, the choice between Bradley and Terilla is open; Gastaldi is the one whose own work is philosophy of language. A Bradley page needs a distinguishing slug. No page by default.
- **Option E: material for the working ideas, in SPLectrum's own voice only.** The three-layer picture from section 5 (free completion; nucleus; named) and the 2026 discovery-agent papers as the nearest literature for "a new concept set wins". This is interpretation and belongs in a post or a SPLectrum-voiced piece, never on a neutral page. It should wait for the full texts of the three preprints.
- **Not yet:** anything on levels above one. The finding is negative for meaning and positive only for architectures; one sentence at most, where the site discusses level-climbing.

## 10. Discard list

- Mahadevan's 2025–26 drafts as backing for anything (single-author overviews; arXiv notes text overlap).
- Villani and McBurney (reported withdrawn).
- The Symbolica business story, beyond one clause if categorical deep learning is ever mentioned.
- Quantum-hardware results for DisCoCirc.
- Sheaf neural networks for graphs, and the many 2026 "sheaf" application papers.
- Magnitude homology for agent identity (Tanner); "Alpay Algebra"; monadic agent frameworks; functor-based bias mitigation. Category-theory vocabulary without bearing on the questions here.
- Marcolli, Chomsky and Berwick: a different programme (grammar-first algebra); belongs, if anywhere, with Chomsky.
- The older concept-formation models (Ehresmann and Vanbremeersch; Healy and Caudell) unless option E is taken up and they are opened.

---

## Sources opened

- **S1.** Bradley, Gastaldi and Terilla, "The Structure of Meaning in Language: Parallel Narratives in Linear Algebra and Category Theory", *Notices of the AMS* 71(2), February 2024, pp. 174–185, DOI 10.1090/noti2868. Read in full from the copy on John Terilla's site: https://raw.githubusercontent.com/jterilla/jterilla.github.io/main/rnoti-p174.pdf
- **S2.** John Terilla's home page (source of https://jterilla.github.io/): https://raw.githubusercontent.com/jterilla/jterilla.github.io/main/index.html
- **S3.** A daily mirror of arXiv listings (id, title, authors, categories, comment, abstract) for cs.CL, cs.AI and cs.CV: https://raw.githubusercontent.com/dw-dengwei/daily-arXiv-ai-enhanced/data/data/YYYY-MM-DD.jsonl . The date after "S3" in a mark is the file. The files for Tuesday to Saturday of each week from 2025-03-18 to 2026-12-12 were searched for category-theory terms ("the S3 sweep"); the mirror has none for 2026-09-08 to 2026-11-28.
- **S4.** Bruno Gavranović's list "Category Theory ∩ Machine Learning": https://raw.githubusercontent.com/bgavran/Category_Theory_Machine_Learning/master/README.md (titles and arXiv numbers only).
- **S5.** lambeq documentation, release notes: https://raw.githubusercontent.com/CQCL/lambeq-docs/main/docs/release-notes.rst ; lambeq README: https://raw.githubusercontent.com/CQCL/lambeq/main/README.md
- **S6.** Tull, Lorenz and Clark, "Towards Compositional Interpretability (Extended abstract)", Applied Category Theory 2024: https://raw.githubusercontent.com/oxford24/oxford24.github.io/main/assets/act-papers/31_towards_compositional_interpre.pdf
- **S7.** English Wikipedia, as last edited: "Bob Coecke" (12 December 2026); "Formal concept analysis" (4 September 2026); "Isbell duality" (15 November 2026); "Presheaf (category theory)" (24 November 2026); "Minimum description length" (30 November 2026); "Grokking (machine learning)" (5 October 2026).
- **S8.** Code repository README for "Meaning Representations from Trajectories in Autoregressive Models": https://raw.githubusercontent.com/tianyu139/meaning-as-trajectories/main/README.md (title and authors only).
