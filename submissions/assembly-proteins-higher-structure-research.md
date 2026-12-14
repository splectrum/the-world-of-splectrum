# Assembly theory, proteins and higher structure — research note

Research note, 2026-12-14. Two claims are tested: that assembly theory uses structure above a plain category, and that proteins are linear sequences that build algorithms.

**Marks.**
- **[C]** checked against a source opened in this round, source named with the place. **A:number** is an arXiv paper: "abs" means the abstract page only (title, authors, dates, comment and journal fields, abstract); a page number means the PDF was read there (PDF page count, not the printed folio). **W "Title"** is the English Wikipedia article, read as wikitext. **SEP "Title"** is the *Stanford Encyclopedia of Philosophy* entry. **Search** is arXiv's own search, run on 2026-12-14; it matches the listing fields (title, abstract, authors, comments), not the full text. "As reported in" means the primary was not opened and the claim is the named secondary source's.
- **[U]** unverified: memory, a web-search summary, or a source that could not be opened. Nothing marked [U] should back a page before the source is opened.
- A sentence starting **"Reading:"** is this note's own inference, not a source's statement.

**Access in this round.** Opened: arxiv.org (abstract pages, PDFs, search), en.wikipedia.org, plato.stanford.edu, huggingface.co. Refused by the network: bioRxiv, PubMed and PubMed Central, PNAS, nobelprize.org, hal.science, montevil.org, Crossref, Semantic Scholar, Europe PMC. OpenReview answered with a bot check. So the assembly-theory and category-theory material is checked against the papers themselves, while the protein-language-model papers, Anfinsen, Bray, Keller, Noble, Hofmeyr and Montévil and Mossio are known here only through arXiv papers that cite them, reference works and search summaries. The list with addresses is in section 8.

**The view under test** (the author's, restated so the note stands alone). Something linear (a continuation, a sequence) gives rise to something multidimensional: a compiled algorithm, which is a set of concepts and their relations, a "language game", running on a bottom line of primitives. Training compiles the line into structure; generating unfolds structure into a line. A new library or language changes the presentation, not what can be expressed, and wins when it shortens descriptions. The levels are objects, arrows, and arrows between arrows. A producer that is itself a product (an object acting as an arrow) would be a shift of level.

**The two claims.**
1. A suspicion that assembly theory (Cronin, Walker and colleagues) uses structure above a 1-category.
2. "Our proteins are linear sequences that build algorithms": a linear sequence folds into a three-dimensional machine that runs a process.

**Summary.**
- Assembly theory's own formal structure does not go up a level. It goes sideways: its basic step takes two objects and gives one, so it is a many-inputs-to-one-output structure (a directed hypergraph; in categorical terms the shape of an operad or multicategory), with no arrows between arrows. Flamm, Merkle and Stadler showed the hypergraph form in 2025. No paper found uses operads, 2-categories or any categorical analysis of assembly theory.
- Producers are named in assembly theory in words only: the environment, memory, catalysts, a "constructor", and from October 2026 an "assembler". None is an element of the assembly space. Cronin and Walker's January 2026 paper says outright that self-reference and semantic closure are not needed at the fundamental level. The acyclic definition "rules out any form of network catalysis" (Flamm and others).
- The level shift the author has in mind is formalised next door, in at least five places: autocatalytic sets (molecules assigned to reactions), the semigroup model (each chemical is a function), Fontana and Buss's AlChemy (every object is a function), Rosen's (M,R)-systems (the makers of arrows are themselves made), and Petri nets with catalysts. Assembly theory has not been joined to any of them; Mathis and others suggest computing assembly indices inside AlChemy, and nobody appears to have done it.
- Claim 2 is supported at its core and needs three corrections. The stored line is the gene, not the protein; the protein chain is a second line that is never read back. The sequence does not build: physics folds it, in a given environment, and the cell's existing machinery translates it. And a folded protein is one machine, one arrow; the algorithm, if the word is used, is spread over the whole cell (Walker and Davies, 2012: "highly delocalized").
- The real level shift in the cell is that the machinery that reads the line is itself written on the line. That loop is what von Neumann, Rosen, Pattee and Hofmeyr each formalised.
- On the string side, the assembly index is now agreed by critics and defenders alike to equal the size of the smallest grammar that generates the string and nothing else. Walker's group adopted the correspondence in June 2026. Nobody links it to library learning; a January 2026 extension with templates (patterns with holes) is the first step towards abstractions that take arguments.

---

## 1. Assembly theory's formal development, 2019–2026

### The original formalisation, checked

- **Definition.** An assembly space is "an acyclic quiver Γ" (a directed graph that may have several edges between two nodes) "along with an edge labelling map φ which associates each edge with a vertex in the quiver". "If for an edge e from object x to object z, φ(e) = y, then this can be thought of as z being constructed through the combination of x and y", and the mirror edge from y to z labelled x must also exist [C, A:1907.04649 pp. 5–6; Definition 11, p. 24]. The minimal vertices are the basis, the "basic objects" [C, p. 6].
- **Maps between spaces.** The paper defines a "quiver morphism" (Definition 10) and "An assembly map is a quiver morphism f: Γ → Δ such that ψ ∘ f_e = f_v ∘ φ" (Definition 17) [C, pp. 24–25]. Theorem 3: under an assembly map the index of the image is at most the index of the original, which is how lower bounds are obtained [C, p. 28]. The worked example maps any space onto whole numbers under addition, where the assembly index of a number is the length of its shortest addition chain [C, pp. 12–13].
- **Vocabulary.** The words "category" and "functor" do not occur in the paper; "quiver", "morphism" and commuting diagrams do [C, text search of the 30-page arXiv PDF]. So the paper has structure-preserving maps and the diagrams that go with them, without naming a category.
- Reading: the label on an edge is an object, so in the drawing an object sits on an arrow. That is not a producer. The label is the second ingredient of a two-ingredient join and is used up in the product. The quiver with labels is a way of drawing a two-input operation with one-input arrows.
- Reading: the assembly map is the one place in the original formalism where a change of presentation is itself an object of study, and it has a direction: a map to a coarser space can only shorten.

### The 2023 paper (read in its arXiv version)

- Sharma, Czégel, Lachmann, Kempes, Walker and Cronin: "Combining a with the copy number defines a new quantity called Assembly which quantifies the amount of selection required to produce a given ensemble of objects" [C, A:2206.02279 abs]. The published version is in *Nature* 622, pp. 321–328, 2023 [C, as cited in A:2408.12137 reference list].
- **The assembly equation.** A = Σ e^(a_i) (n_i − 1) / N_T, where a_i is the assembly index of object i, n_i its copy number and N_T the total number of objects [C, A:2206.02279 p. 8].
- **Ensembles.** The overlap in the construction of several objects "is called a joint assembly space" [C, p. 9]. Four spaces are named: Assembly Universe, Assembly Possible, Assembly Contingent, Assembly Observed [C, pp. 11–13].
- **Producers, in words.** The structure of assembly pathways "implicitly implies two features of the environment the object is found in: (1) there are objects in its environment that can constrain the steps in the pathway and (2) these objects themselves have been selected because they must be retained over subsequent steps to physically instantiate the memory needed to build the target object. Among the most relatable examples of this are enzyme catalysts in biochemistry" [C, p. 6]. The paper cites constructor theory (Deutsch and Marletto; Marletto) at this point [C, references 20–21].
- Reading: the catalyst is in the prose and in the copy number, not in the mathematics. The assembly space has no element that stands for "the thing that makes the join happen".

### 2024–2026

- **Kempes and others (2024).** The assembly index "is formally not equivalent to other commonly used complexity measures from computer science and information theory including Shannon entropy, Huffman encoding, and Lempel-Ziv-Welch compression" [C, A:2406.12176 abs]. Published in *npj Complexity* 2, 27 (2025) [C, as cited in A:2606.15499 reference 19]. The word "grammar" does not occur in the arXiv text [C, text search].
- **Flamm, Merkle and Stadler, "Assembly in Directed Hypergraphs" (2025).** The fullest outside analysis of the formalism, published in *Proceedings of the Royal Society A* 481 [C, as cited in A:2606.15499 reference 20]. A directed hypergraph is a graph whose arrows may have several tails and several heads; a B-hypergraph is one whose arrows have a single head.
  - "assembly pathways coincide with certain minimal hyperpaths in B-hypergraphs" [C, A:2505.22826 abs]. Proposition 2.1: "There is a 1-1 correspondence preserving groundedness and reachability between assembly spaces in the sense of [Marshall and others] and acyclic subhypergraphs of B-hypergraphs satisfying |E−| = 2 for all hyperedges" [C, p. 5]. In plain terms: an assembly space is exactly a network of two-in, one-out steps.
  - On the original choice of quivers: "While directed multigraphs, also known as quivers, are certainly appealing from the point of view of category theory and algebra, they need to be endowed with an additional edge labeling function in the context of assembly theory that can be inconvenient two work with" [C, p. 3; "two" as printed]. This is the only remark connecting assembly theory to category theory found in any of the thirteen assembly-theory PDFs searched.
  - On catalysts: "In particular, acyclicity rules out any form of network catalysis", and the paper relaxes the definition so that general reaction networks, with by-products and cycles, are covered [C, p. 9].
  - On rules: "Chemical graph transformation are naturally modeled by means of double-pushout graph rewriting"; "Assembly in the sense of Cronin and Walker is therefore in essence the inverse of retrosynthetic analysis", the chemist's method of planning a synthesis by cutting the target apart, in use since the 1960s [C, p. 11].
  - On compression: "Assembly, therefore, can also be regarded as a grammar compressor with derivation rules defined by the underlying physical, chemical, or biological processes" [C, p. 2].
  - The paper takes no side on the empirical disputes [C, p. 17].
- **Siebert, Chowdhury, Slocombe and Walker, "Assembly Spaces: Formal Definitions and Fast Methods for Approximating Assembly Indices" (June 2026).** The theory side's own restatement.
  - "An Assembly Space is denoted 𝔸 = (Ω, J), may be defined by a set of Objects, Ω, and a ternary relationship over that set": J(x, y, z) = 1 when a joining operation turns x and y into z [C, A:2606.15499 p. 14]. The quiver is gone; the two-in, one-out step is stated directly.
  - For a set of objects the shortest shared path gives "the Joint Assembly Index" [C, p. 14].
  - "This substrate-dependence is the most critical distinction between assembly theory and algorithmic complexity" [C, p. 14].
  - The different ways of writing a path in the literature are placed in "a lattice, which provides a unified hierarchy" [C, p. 5].
  - It cites Flamm and others, whose "formalism gives the same assembly index but different a structure to paths" [C, p. 21]. The grammar part is in section 4 below.
- **Jirasek, Sharma, Wong, Munro and Cronin, "Quantifying the Emergence of Selection Prior to Biological Evolution" (December 2025).** Peptide mixtures made without direction explore sequence space "almost uniformly, yielding exploration ratios of 0.85-0.95, whereas reactions influenced by evolved proteases generate markedly lower ratios (0.51-0.75) and elevated A" [C, A:2512.18752 abs]. Selection was introduced through "specific catalysts constructed form the same building blocks" [C, p. 7; "form" in the original]: the proteases are themselves peptide chains. The shift in the measures is "not generic consequences of catalysis, but reveal quantitatively the evolutionary history encoded in the enzyme structure" [C, p. 11]. Word test: the paper's "higher-order specificity" [C, p. 11] means that the enzyme's preference depends on up to four neighbouring amino acids. It is not a statement about levels of structure.
- **Cronin and Walker, "The Physics of Causation" (January 2026, third version April 2026).** "Assembly theory (AT) introduces causation as a material property" [C, A:2601.00515 abs].
  - The producer is placed outside the object: persistence in many copies "requires a mechanism was selected that itself persists in the environment, which allows the object to be reproduced faithfully (sometimes referred to in the abstract as a constructor, see e.g. von Neumann or Deutsch)" [C, p. 7]; "the probability for forming a ribosome should be assigned to the cell, not the ribosome" [C, p. 21].
  - Assembly theory is said to unify "the Aristotelian notion of a formal cause (the informational plan) as one and the same as his notion of material cause (the stuff something is made of)" [C, p. 25].
  - "open-ended evolutionary processes cannot be fully characterised as closed computations over fixed symbols and rules" [C, p. 38].
  - On the loop: "Concepts like 'top-down causation', 'self-reference', and 'semantic closure' introduce paradoxes"; "we do not regard these features as necessary to a fundamental physics of open-ended evolution; instead, they are emergent, effective properties" [C, p. 44].
  - Reception: Moriarty's comment argues that the paper equates clock time with a multiple of a dimensionless count and "fails elementary dimensional analysis" [C, A:2611.31339 abs].
- **Yeddanapudi, Sharma, Seet and Cronin, "Developing the Statistical Mechanics of Evolving Assembly Spaces" (October 2026)** introduces "the concept of an assembler, a machine that constructs objects contingent on previous states and is represented by bitwise operations" [C, A:2610.15695 abs], "a thermodynamic state-machine engine" [C, p. 7]. Reading: this is the first formal producer in the programme. It stands outside the assembly space and is not itself one of the assembled objects.
- **Walker.** Her 2026 essay presents the theory as a metrology, a way of measuring molecular complexity in origin-of-life experiments [C, A:2602.18203 abs]. *Life as No One Knows It* (2024) was not opened; from memory it presents life as the process by which information comes to cause the existence of objects, with high-assembly objects as its evidence [U].
- **Withdrawn.** A June 2026 paper proposing "assembly algebras" with toric ideals and matroids was withdrawn by its author on 10 December 2026 "due to mathematical errors" [C, A:2606.21363 abs].

### What the search shows

- The phrase "assembly theory" matches 35 arXiv records; none is categorical by title. "Assembly theory" combined with "category" or with "operad" matches nothing [C, Search].
- "Functor" and "operad" occur in none of the thirteen assembly-theory PDFs opened (the papers above, plus the critiques and complexity papers in section 4); "category" occurs only in the Flamm remark and in the everyday sense [C, text search].
- A web search for assembly theory with categorical terms returned the core papers and nothing categorical [U, search summary].

---

## 2. Category theory and its neighbours: chemistry, assembly, organisms

**Three ways to leave a plain category.** A category has objects and arrows, each arrow with one source and one target.
- *Sideways.* "A multicategory is a generalization of the concept of category that allows morphisms of multiple arity", also called a coloured operad; an operad "consists of abstract operations, each one having a fixed finite number of inputs (arguments) and one output, as well as a specification of how to compose these operations" [C, W "Multicategory"; W "Operad"]. A Petri net allows several inputs and several outputs: it has "places and transitions", and "A transition is enabled if all places connected to it as inputs contain at least one token" [C, W "Petri net"].
- *Upwards.* Arrows between arrows (2-cells), as in a 2-category or a double category.
- *Inwards.* An object whose elements are arrows: in a cartesian closed category any two objects Y and Z have an "exponential" Z^Y, the object of arrows from Y to Z [C, W "Cartesian closed category"].

Reading: "an object acting as an arrow" can mean any of the last two or something else again (an object that switches arrows on). The literature below uses all of them, and they are not the same.

### Reaction networks as categories

- Baez and Pollard: "Reaction networks, or equivalently Petri nets, are a general framework for describing processes in which entities of various kinds interact and turn into other entities"; "We treat open reaction networks as morphisms in a category" [C, A:1704.02051 abs].
- Baez and Master: open Petri nets are better treated "as morphisms of a symmetric monoidal double category"; the semantics "gives for each open Petri net a category whose morphisms are the processes that this net can carry out" [C, A:1808.05415 abs]. Here the second level is real, but its 2-cells are maps between networks, not catalysts.
- Baez, Genovese, Master and Shulman: Petri nets and their variants "generate" monoidal categories of several kinds [C, A:2101.04238 abs].

### Catalysts treated formally

- Baez, Foley and Moeller define "a 'catalyst': an entity that is neither destroyed nor created by any process it engages in". A Petri net with chosen catalysts gives a construction that "maps any list of catalysts from the chosen set to the category whose morphisms are all the processes enabled by this list of catalysts" [C, A:1904.03550 abs; p. 2]. In plain terms: which objects are present decides which arrows exist. The catalysts are fixed; none is produced.
- Genovese, Loregian and Palombi give transitions a limited supply of firings ("mana") to model "chemical reactions that depend on enzymes to work", extended to the case "where the byproducts of some chemical reaction are exactly the enzymes that another reaction needs to work" [C, A:2101.06234 abs]. This is the nearest categorical treatment found of a producer that is produced.

### Operads

- Spivak: wiring diagrams "form the morphisms of an operad", "capturing this self-similarity" of nesting [C, A:1305.0297 abs]. Libkind, Baas, Patterson and Fairbanks: dynamical systems as algebras of such operads, "composed in a hierarchical style" [C, A:2105.12282 abs].
- Melliès and Zeilberger: "any context-free grammar encodes a functor of operads from a freely generated operad into a certain 'operad of spliced words'" [C, A:2212.09060 abs].
- Reading: since an assembly path on strings is a context-free grammar (section 4), this is the missing bridge. An assembly path is a composite operation in a free operad, and the units and joins are the operad's generators. Nobody has written this down for assembly theory. No operadic treatment of chemical reaction networks or self-assembly was found on arXiv ("chemical reaction networks" with "operad": no results) [C, Search].
- Spivak, Giesa, Wood and Buehler applied category theory to protein materials through "ologs", concept webs with a categorical definition, and showed that an olog for protein filaments and one for a social network "feature identical category-theoretic representations" [C, A:1103.2273 abs]. This is about structure and function at several scales, not about folding.

### Chemistry as graph rewriting

- Double-pushout (DPO) rewriting is defined inside category theory: a rule is a "span" in "the category of finite graphs and graph homomorphisms" [C, W "Double pushout graph rewriting"]. Andersen, Flamm, Merkle and Stadler's software generates reaction networks "from graph grammar descriptions, where rewrite rules model reaction patterns", shown as "directed hypergraphs" [C, A:1603.02481 abs].
- On catalysis, a 2022 paper by the same group with Fontana composes the rules of a mechanism's steps into one rule and finds "a spectrum of catalytic entanglement of enzyme and substrate, de-emphasizing the notion of a singular catalyst in favor of a collection of catalytic sites that can be distributed across enzyme and substrate" [C, A:2201.04515 abs].

### Autocatalytic sets: objects assigned to arrows

- Kauffman's autocatalytic sets were "mathematically formalized as reflexively autocatalytic and food-generated sets, or RAF sets" by Steel and by Hordijk and Steel [C, A:2303.01809 p. 1]. A chemical reaction system has molecule types X, reactions R, a food set F, and "C ⊆ X × R is a set of catalysis assignments. A catalysis assignment is a pair (x, r) with x ∈ X and r ∈ R, indicating that molecule type x can catalyze reaction r" [C, p. 2]. In plain terms: a table saying which object enables which arrow.
- Loutchko turns the table into algebra: "The function of a chemical is defined by the simultaneous occurrence of all the reactions it catalyzes", written φ_x, and the functions of all chemicals generate a semigroup under composition and union [C, A:2207.05335 pp. 10–11]. Here each object literally is a map on the states of the system.
- No categorical treatment of autocatalytic sets was found ("autocatalytic" with "category theory": no results) [C, Search].

### AlChemy: every object is a function

- Fontana and Buss's model of the 1990s "was based on the construction and composition of λ expressions—objects whose internal structure determines their relation and interaction with each other" [C, as described in A:2408.12137 p. 1]. Two expressions meet, one is applied to the other, and the result is a new expression. So each object is at once a thing and an operation on things.
- Mathis, Patel, Weimer and Forrest re-ran it in 2024: stable organisations "emerge more frequently than previously expected" but "cannot be easily combined into higher order entities" [C, A:2408.12137 abs]. They suggest the join with assembly theory: "By tracking the Assembly Index and the Assembly Space of λ expressions through time in simulations, one might be able to detect selection" [C, p. 16]. Mathis is an assembly-theory author.
- Pratt-Johns and others (2026) "construct a functor that gives a dynamics to an algebraic model of interacting components", generalising AlChemy [C, A:2603.09431 abs]. A first categorical step, on the dynamics only.

### Rosen, Hofmeyr, Pattee: the makers are made

- **Rosen's (M,R)-systems.** A metabolic component is a map f: A → B, read as an enzyme. A repair component Φ_f has as its range "H(A, B), the set of maps between A and B": it makes the enzyme. To stop the regress, Rosen argued that the maker of Φ_f "could be identified with an element from the range of f", giving A → B → H(A, B) → H(B, H(A, B)) with the last map supplied from inside [C, as set out in A:1705.03322 pp. 6–8]. Rosen's summary: "organisms are closed to efficient causation" [C, as quoted in A:1705.03322 abs]. In reference-work words, "the catalysts ('efficient causes' of metabolism, usually identified as enzymes) are themselves products of metabolism" [C, W "Robert Rosen (biologist)"].
- Reading: this is the "inwards" move. Arrows are collected into an object, so that an arrow can be the output of another arrow. It needs no 2-cells.
- **Standing.** Rosen's work "is one of the earliest, if not the earliest application of category theory outside mathematics" [C, A:1705.03322 p. 2]. It is contested. Landauer and Bellman "claimed that some of the mathematical formulations used by Rosen are problematic from a logical viewpoint" [C, W "Robert Rosen (biologist)"]. Siekmann argues that "Rosen's relational models are a particular type of mechanistic model", not a different kind, and that closure to efficient causation "should be considered as a hypothesis to be tested" [C, A:1705.03322 abs]. Louie's *More Than Life Itself* (2009) continues the programme [C, W "Robert Rosen (biologist)", title and date only].
- **Hofmeyr's (F,A)-systems** (fabrication, assembly), as reported by López-Díaz and Gershenson: they "extend Rosen's approach by incorporating freestanding formal causes". A freestanding formal cause is "an independently specified sequence of rules", such as a template. An intrinsic one is built into the material: "unfolded polymers folding into functional conformations under suitable conditions", where "the monomer sequence of the polymer acts as an informed material cause—it folds predictably when placed in a particular physical context". The system is then "closed to efficient causation while being open to formal causation" [C, as reported in A:2404.04374 pp. 6–7]. A search summary of Hofmeyr's 2021 abstract agrees: formal cause is included explicitly and "arrests the infinite regress" [U].
- **Pattee's semantic closure**, in the same paper's words: "the self-referential condition where a system's symbols control the construction of its own interpretive mechanisms" [C, as stated in A:2404.04374 p. 3].
- **Montévil and Mossio**, "Biological organisation as closure of constraints" (*Journal of Theoretical Biology*, 2015): constraints act on processes without being changed at the time scale concerned, and in an organism each constraint depends on, and helps maintain, others [U, search summary; the paper was not opened]. Whether their formalism has arrows between arrows could not be checked.

### Two older statements of the same loop

- **Von Neumann.** The self-reproducing machine has "a 'description' of ('blueprint' or program for) itself, a universal constructor mechanism that can read any description and construct the machine", and a copier. The description "has a double use; being both an active component of the construction mechanism in reproduction, and being the target of a passive copying process" [C, W "Von Neumann universal constructor"].
- **Constructor theory.** "A physical system with some attribute C is a constructor, capable of performing the task T if" it delivers the outputs whenever given the inputs and "retains the ability to do so again"; "only approximate constructors exist, e.g. catalysts or robots" [C, A:1407.0681 p. 7]. Marletto's result: "under no-design laws an accurate replicator requires the existence of a 'vehicle' constituting, together with the replicator, a self-reproducer" [C, abs].

### Which go above level one

| Framework | What the "extra" structure is | Producer is produced? |
|---|---|---|
| Assembly spaces (Marshall; Siebert) | two-in, one-out steps (sideways) | no |
| Directed hypergraphs (Flamm and others) | many-in, many-out steps (sideways) | not formally; cycles allowed |
| Open Petri nets (Baez and Master) | maps between networks as 2-cells (upwards) | no |
| Petri nets with catalysts (Baez, Foley, Moeller) | objects select categories of processes | no, catalysts fixed |
| Nets with mana (Genovese and others) | enrichment by a functor | yes, enzymes as by-products |
| RAF sets (Hordijk and Steel) | a relation between objects and arrows | yes, by definition of the set |
| Semigroup model (Loutchko) | each object is a function | yes |
| AlChemy (Fontana and Buss) | each object is a function | yes |
| (M,R)-systems (Rosen) | arrows collected into objects (inwards) | yes, that is the point |

Reading: the table is this note's sorting, not any source's. The "yes" rows achieve the loop without arrows between arrows. In the formal literature the producer-as-product is a closure (a loop through one level), not a higher level.

---

## 3. Proteins: a line that folds into a machine

### The core, as molecular biology states it

- **Two lines.** Crick, 1958: "the specificity of a piece of nucleic acid is expressed solely by the sequence of its bases, and that this sequence is a (simple) code for the amino acid sequence of a particular protein"; on folding he suggested that "the folding is simply a function of the order of the amino acids" [C, as quoted in W "Sequence hypothesis"; the 1958 paper was not opened].
- **One direction.** "once 'information' has passed into protein it cannot get out again"; "Information means here the precise determination of sequence" [C, Crick 1958 as quoted in SEP "Biological Information", 2024].
- **The code.** It "maps triplets of RNA sequences (codons) to amino acids"; it is "combinatorial, and it is often claimed to be (in a sense to be elucidated) arbitrary. This suggests that some steps in this process are analogous to symbolic phenomena" [C, SEP "Biological Information"].
- **Folding.** "Protein folding is the physical process by which a protein, after synthesis by a ribosome as a linear chain of amino acids, changes from an unstable random coil into a more ordered three-dimensional structure. This structure permits the protein to become biologically functional or active" [C, W "Protein folding"].
- **Anfinsen's dogma**, "also known as the thermodynamic hypothesis": "at least for a small globular protein in its standard physiological environment, the native structure is determined only by the protein's amino acid sequence"; the native structure is "a unique, stable and kinetically accessible minimum of the free energy" [C, W "Anfinsen's dogma"]. Word test: "dogma" is the later label; "thermodynamic hypothesis" is the name tied to Anfinsen. His Nobel lecture was not reachable.
- **Levinthal's paradox** (1969): a search through all conformations "would take longer than the age of the Universe", yet folding is fast, "suggesting that the intermediate structures are steered to a stable state through an uneven energy landscape" [C, W "Levinthal's paradox"].

### Where one line, one fold, one function breaks

- Chaperones: "at least some chaperones are required for the proper folding of their subject proteins", though "The majority of molecular chaperones do not convey any steric information for protein folding" [C, W "Anfinsen's dogma"; W "Chaperone (protein)"].
- Disorder: an intrinsically disordered protein "lacks a fixed or ordered three-dimensional structure"; "an estimated 30-40% of residues in the eukaryotic proteome" lie in disordered regions [C, W "Intrinsically disordered proteins"].
- Fold-switching: "around 0.5–4%" of proteins in the Protein Data Bank are estimated to be metamorphic; prions are stable folds that differ from the native one [C, W "Anfinsen's dogma"].
- Moonlighting: "a phenomenon by which a protein can perform more than one function" [C, W "Protein moonlighting"].
- Reading: these do not overturn the headline (sequence, in a given environment, largely fixes structure). They mark where "the sequence builds" has to become "the sequence, the solvent, the helpers and the partners build".

### Machines and computation

- "Kinesins and ribosomes are examples of molecular machines" [C, W "Molecular machine"]. The ribosome's "catalytic core is made of RNA", with protein doing other steps [C, W "Ribosome"]. The code itself is enforced by proteins: "Aminoacyl tRNA synthetases (enzymes) catalyze the bonding between specific tRNAs and the amino acids that their anticodon sequences call for" [C, W "Translation (biology)"]. Reading: the enzymes that apply the code are products of the code.
- Bray, "Protein molecules as computational elements in living cells" (*Nature* 376, 1995): many proteins serve mainly to transfer and process information, linked into biochemical "circuits" that perform "amplification, integration and information storage" [U, search summary]. His book is *Wetware: A Computer in Every Living Cell* (2009) [C, W "Dennis Bray", title and date only]. Note the unit: the computation is in circuits of proteins, not in one protein.
- Walker and Davies, "The Algorithmic Origins of Life" (2012; *J. R. Soc. Interface*, 2013) is the closest published statement of claim 2, from one of assembly theory's two principals, and it corrects the claim as it makes it:
  - "DNA is not a blueprint for an organism: no information is actively processed by DNA alone" [C, A:1207.4803 p. 2].
  - "all known life functions in a manner akin to von Neumann automaton, where DNA provides a (partial) algorithm, ribosomes act as the core of the universal constructor" [C, p. 7].
  - "The algorithm for building an organism is therefore not only stored in a linear digital sequence (tape), but also in the current state of the entire system"; "The algorithm itself is therefore highly delocalized, distributed inextricably throughout the very physical system whose dynamics it encodes" [C, p. 7].
  - The ribosome "is not included in the universality class it operates on and it therefore does not directly construct itself" [C, p. 6, footnote 5].
- Brenner (2012), on Schrödinger: he "confused the program and the constructor"; "The code script contains only a description of the executive function, not the function itself" [C, as quoted in W "Von Neumann universal constructor"].

### The "genetic program" and its critics

- The phrase is usually traced to 1961, to Jacob and Monod and to Mayr. A 2015 historical paper is reported as finding the words "genetic program" verbatim in neither 1961 article [U, search summary; check before any page states an origin].
- A strong modern statement: "Development is the execution of the genetic program for construction of a given species of organism" [C, Davidson 2006 as quoted in SEP "Developmental Biology", revised 2025].
- The critics: "The strongest claims about genetic programs or the genetic control of development have empirical and conceptual drawbacks that include an inattention to plasticity and the role of the environment ..., an ambiguity about the locus of causal agency, and a reliance on metaphors drawn from computer science (Gilbert and Epel 2009; Keller 2002; Moss 2002; Robert 2004)" [C, SEP "Developmental Biology"]. The post-genomic gene "was disassociated from the notion of a 'genetic program', which was criticized as embodying a preformationist view of development (Keller 2000; Moss 1992; Robert 2004)" [C, SEP "Gene", 2022]. Whether any concept of information supports "a special or privileged explanatory role" for genes "remains contested" [C, SEP "Biological Information"].
- Noble's *The Music of Life* (2006) "is critical of the ideas of genetic determinism and genetic reductionism"; it is "not reasonable to privilege one level of understanding over all others" [C, W "Denis Noble"]. His line that there is no genetic program is from memory [U].
- Rosen is reported as holding that a protein's function cannot be read from the coded sequence alone, because of folding [C, W "Robert Rosen (biologist)"; the paragraph gives no source, so treat as weak].
- From the relational side: such systems show "how hierarchical cycles cannot be fully captured by algorithmic models due to their intrinsic collective impredicativity (Jaeger et al., 2024)" [C, as stated in A:2404.04374 p. 7].

### The same move in a machine: protein language models

- A protein language model is trained on sequences alone, by predicting hidden amino acids. ESM-2 "is a state-of-the-art protein model trained on a masked language modelling objective" [C, Hugging Face model card facebook/esm2_t33_650M_UR50D].
- **Structure from sequence statistics.** Attention in such models "captures the folding structure of proteins, connecting amino acids that are far apart in the underlying sequence, but spatially close in the three-dimensional structure", and "focuses on progressively more complex biophysical properties with increasing layer depth" [C, A:2006.15222 abs; Vig and others, ICLR 2021]. Rao and others (2020) report that attention maps learn residue contacts from the language-modelling objective alone [U, search summary]. Lin and others (*Science*, 2023): as models are scaled up to 15 billion parameters "an atomic-resolution picture of protein structure emerges in the learned representations" [U, search summary].
- **ESMFold** "does not require any lookup or MSA step" (an MSA is an alignment of related sequences) [C, Hugging Face model card facebook/esmfold_v1]; it "replaces the multiple sequence alignment with the latent space of a protein language model" [C, W "AlphaFold"].
- **What is learned.** The survey view: models such as ESM-1b have "the advantage of learning the grammar of proteins even without using evolutionary information" as an input [C, A:2211.16742 p. 14], with the caution that "proteins are not human languages" [C, p. 8]. Why it can work: positions that are in contact in the fold change together across evolution, so contacts can be inferred statistically from many related sequences [C, A:2211.16742 p. 8, figure 3]. Zhang and others (*PNAS*, 2024) argue that ESM-2 "stores statistics of coevolving residues" and predicts contacts "by storing motifs of pairwise contacts", which they present as a limitation [U, search summary]. AlphaFold "relies, to some extent, on co-evolutionary information from similar proteins" [C, W "AlphaFold"].
- **Looking inside.** Sparse autoencoders on ESM-2 find "up to 2,548 human-interpretable latent features per layer" matching "binding sites, structural motifs, and functional domains" [C, A:2412.12101 abs]; on the model behind ESMFold they allow "targeted steering" of predicted structure [C, A:2503.08764 abs].
- **The reverse direction** exists only in the machine: "inverse folding" models go from a structure to sequences that would fold into it [U, memory]. The term is in current use: an arXiv search on inverse folding and protein design returned eight records [C, Search, titles only].
- Reading: here the linear-to-multidimensional move is run by a machine and it works, which supports the working view. But the model compiles the *corpus* of lines that evolution wrote, not one line; the statistics that carry the structure are statistics across relatives. A cell folds one chain by physics. The two compile steps are different operations that reach the same structure.

---

## 4. Assembly index, grammars and library learning

- **The equivalence, from the critics.** "the generative/assembling process in an assembly space is strictly equivalent to a Context-Free Grammar (CFG), while the assembly index value is equivalent to the size of such a compressing grammar" [C, A:2403.06629 p. 2; Theorem 7, p. 25; Abrahão and others].
- **From complexity theory.** Masierak: "determining the ASI is computationally equivalent to finding the shortest straight-line program (SLP)" generating the string; the decision problem is NP-complete, by reduction from "the classical smallest grammar problem" [C, A:2604.16302 abs; p. 2]. A straight-line grammar "generates exactly one string" [C, W "Straight-line grammar"].
- **From the chemists.** Flamm and others restate the grammar: "there is one derivation rule for every non-terminal", so the number of rules equals the assembly index; but a grammar read off a shortest chemical pathway "will in general not be the smallest grammar", because the smallest grammar "would correspond to assembly in a setting where essentially any combination of building block is feasible" [C, A:2505.22826 pp. 7–8].
- **From the theory side.** Siebert and others (Walker's group): "the problem of finding a shortest assembly path in 𝔸 can be translated to the problem of finding a smallest grammar in 𝒢" [C, A:2606.15499 p. 22]. For molecules they use hyperedge replacement grammars, where the match "stops us just short of full structural equivalence to the causal structure encoded in the assembly space", though the smallest grammar's size still equals the molecular assembly index [C, p. 27]. They then reuse compression tools: RePair for an upper bound, an LZ-derived lower bound [C, pp. 28, 32]. Re-Pair builds a grammar "by recursively replacing the most frequent pair of characters" [C, W "Re-Pair"].
- **Empirical.** Bieniawski tests eight compression algorithms as estimators of the index on 408 strings, 40 of them "natural biological sequences (genomic and proteomic)", and concludes they are "practical tools for ASI estimation" [C, A:2608.19228 abs].
- Reading: the 2024 dispute was whether the index is "just" compression. By mid-2026 both sides state the grammar correspondence. What remains in dispute is what follows from it: the critics say redundancy; the defenders say the measure's value lies in being tied to a substrate's own joins and to a measurement.

### Towards library learning

- **Templates.** Masierak's "Templated Assembly Theory" adds "templates: patterns with holes (wildcard positions) that are subsequently filled by previously assembled motifs, possibly at many positions in parallel" [C, A:2602.04889 p. 2]; the templated index is never larger than the canonical one and can be strictly smaller [C, p. 2]. Reading: a straight-line grammar's rules are constants (a name for a fixed piece). A template is a piece with a slot, which is the step from a constant to a function with an argument, and library-learning systems such as DreamCoder work with functions. This paper is the nearest thing found to a bridge.
- **Reuse across a corpus.** The joint assembly index of a set of objects is the shortest path that builds all of them [C, A:2606.15499 p. 14]. Reading: that is the library-learning objective in miniature, one shared stock of parts chosen to shorten the building of many targets, without the two-part accounting (cost of library plus cost of programs) that minimum description length uses.
- **A sibling measure.** The "ladderpath index" "counts the minimum steps needed to reconstruct a sequence through hierarchical reuse of repeated substructures"; its authors relate it to algorithmic information theory and to "the chunking mechanisms proposed in cognitive science", and find that the reusable units it extracts from text "overlap with words and morphological components" [C, A:2606.11531 abs].
- **Older relative.** Sequitur (Nevill-Manning and Witten, 1997) "infers a hierarchical structure (context-free grammar) from a sequence of discrete symbols" [C, W "Sequitur algorithm"]; Siebert and others cite Nevill-Manning's work on hierarchical grammars [C, A:2606.15499 reference 49].
- **No direct link.** "Library learning" combined with "assembly" matches no arXiv record; "smallest grammar" with "molecules" matches none [C, Search].

---

## 5. Where it meets the two claims

### Claim 1: assembly theory uses structure above a 1-category

**Supported**
- The formal structure is not a plain category. Its steps take two inputs, which is why the original authors needed a labelled quiver and why the 2025 and 2026 papers replaced it with hypergraphs and a ternary relation.
- A real catalyst experiment exists inside the programme: proteases, "constructed form the same building blocks" as their products, shift the measured Assembly (Jirasek and others).

**Sharpened**
- "Above" is the wrong direction for what is there. The structure is wider (many-to-one: the shape of an operad), not higher (no arrows between arrows).
- There is one genuinely "between presentations" notion in the 2019 paper, the assembly map, and it only ever shortens.
- A producer that is a product is, in every formal treatment found, a closure through one level (a relation between objects and arrows, objects that are functions, or arrows gathered into an object). None of them uses 2-cells for it. If the working view wants the producer-as-product to count as a level shift, the mathematics on offer is the exponential object or the function-valued object, not the 2-category.

**Contradicted**
- Assembly theory keeps the producer out of the formalism on purpose. Cronin and Walker (2026) put the constructor in the environment and call self-reference and semantic closure "emergent, effective properties", not fundamentals.
- The acyclic definition excludes catalytic cycles (Flamm and others).
- No categorical, operadic or 2-categorical paper on assembly theory exists on arXiv as of 2026-12-14.

**Untouched**
- Whether the assembly index can be defined for systems with catalysts or closure, and what it would count there.
- Whether Walker's 2024 book says more about producers than the papers do (not opened).

### Claim 2: proteins are linear sequences that build algorithms

**Supported**
- Sequence fixes structure for a typical small protein in its normal environment (Crick's sequence hypothesis; Anfinsen's thermodynamic hypothesis). Structure gives function. A line becomes a three-dimensional machine.
- The line-to-structure step can be learned from lines alone (protein language models; ESMFold), and the learned model has an interpretable vocabulary of features (motifs, binding sites, domains).
- The von Neumann reading, endorsed loosely by Walker and Davies: DNA as "(partial) algorithm", ribosome as core of the constructor.

**Sharpened**
- Which line. The stored and copied line is nucleic acid. The protein chain is a second, translated line that folds once and is never read back; nothing in the cell turns a fold into a sequence. "Generating unfolds structure into a line" has a counterpart in machines (inverse folding) and none in the cell.
- Who builds. The sequence is, in Hofmeyr's term as reported, an "informed material cause": it "folds predictably when placed in a particular physical context". The building is done by physics and by machinery that already exists. Brenner's wording: the code script is a description of the function, "not the function itself".
- What is built. One folded protein is one machine, one enabled reaction. The algorithm is in circuits of proteins (Bray) and in the state of the whole cell (Walker and Davies: "highly delocalized").
- Where the level shift is. Not in folding. It is that the readers of the line (synthetases, ribosomal proteins, polymerases) are written on the line. Rosen called this closure to efficient causation; Pattee, semantic closure.
- What the machine compiles. A language model compiles the evolutionary corpus, and its structural knowledge is largely co-variation across related sequences. That fits "training compiles the line into structure" if the line is the corpus.

**Contradicted**
- "Program" and "algorithm" as literal descriptions are contested from several sides: the developmental-systems critics (Keller, Moss, Robert) on the "genetic program"; Noble on privileging the genome; the relational biologists and Jaeger and others on whether organisms are algorithmic at all; and Cronin and Walker (2026) themselves, for whom open-ended evolution "cannot be fully characterised as closed computations over fixed symbols and rules".
- One sequence does not always mean one fold or one function (disorder, fold-switching, prions, moonlighting, chaperone dependence).

**Untouched**
- No source found describes a folded protein as a compiled set of concepts and relations, or folding as a change of presentation that shortens a description.
- No categorical account of folding (line to structure as a structure-preserving map) was found.

---

## 6. What looks open

- **Assembly spaces as operads.** The pieces exist separately: assembly path = context-free grammar (four independent papers); context-free grammar = functor of operads (Melliès and Zeilberger). Putting them together would give assembly theory a categorical form, and would say exactly what "reuse" is (copying an intermediate for free, which a resource-counting formalism such as a Petri net does not allow; Flamm and others note the index equals the plain pathway cost only when "no head is used more than once" [C, A:2505.22826 p. 11]).
- **An assembly index with producers.** Flamm and others open the door by dropping acyclicity; the RAF formalism already has the catalysis table. A measure that counts joins and credits a catalyst that is itself assembled has not been defined.
- **Assembly theory inside AlChemy.** Proposed in 2024 by an assembly-theory author; no follow-up found. It is the one setting where objects are functions and an assembly index could be computed.
- **Assembly index and library learning.** Templated assembly is a first step from constants to functions. The joint assembly index is a library objective without a description-length accounting. Nobody has compared the two on the same corpus.
- **The assembly map as change of language.** It is defined, it has a theorem, and it has not been developed since 2019.
- **Folding and compression.** Whether the fold, or the model's internal features, is a shorter description of the family of sequences than the sequences themselves is a question the sources approach (coevolution statistics, motif features) without asking.

## 7. Open questions and checks outstanding

1. Crick 1958, "On protein synthesis": both quotations are via reference works. Check the paper (pages 144, 152–153 as cited there).
2. Anfinsen's own wording of the thermodynamic hypothesis (Nobel lecture, 1972; *Science*, 1973).
3. The protein-language-model primaries: Rives and others (*PNAS*, 2021), Rao and others (ICLR 2021), Lin and others (*Science*, 2023), Zhang and others (*PNAS*, 2024). All claims from them here are [U] or second-hand.
4. Bray 1995 and *Wetware*; Keller, *The Century of the Gene* (2000); Noble, *The Music of Life* (2006): exact positions and wording.
5. The origin of "genetic program": Jacob and Monod 1961, Mayr 1961, and the 2015 history that questions the attribution.
6. Hofmeyr 2021 and Montévil and Mossio 2015 at source; in particular what kind of formal object a "constraint" is.
7. Rosen's own text (*Life Itself*, 1991) for "closed to efficient causation", and Louie (2009) for the categorical form; the Wikipedia article on Rosen is uneven and partly unsourced.
8. Walker, *Life as No One Knows It*: what it says about constructors, memory and information.
9. The published versions of the assembly papers (the *Entropy* 2022 title and any changes from the arXiv text; the *Nature* 2023 text against arXiv version 3).
10. Fontana and Buss's original papers, here known only through the 2024 re-analysis.

## 8. Blocked or unopened sources

Refused by the network (host not allowed):
- bioRxiv: https://www.biorxiv.org/content/10.1101/2022.07.20.500902v3 (Lin and others); https://www.biorxiv.org/content/10.1101/2020.12.15.422761v1 (Rao and others); https://www.biorxiv.org/content/10.1101/2024.01.30.577970v1 (Zhang and others); https://www.biorxiv.org/content/10.1101/2021.06.07.447371v2 (Hofmeyr)
- PubMed and PubMed Central: https://pubmed.ncbi.nlm.nih.gov/36927031/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11551344 (Zhang and others); https://pmc.ncbi.nlm.nih.gov/articles/PMC4512536 (the 2015 history of "genetic program")
- PNAS: https://www.pnas.org/doi/10.1073/pnas.2016239118 (Rives and others)
- Nobel Prize site: https://www.nobelprize.org/prizes/chemistry/1972/anfinsen/lecture/
- HAL and the author's site: https://hal.science/hal-01192916 (Montévil and Mossio)
- Crossref, Semantic Scholar, Europe PMC (lookup services)

Bot check: https://openreview.net/forum?id=fylclEqgvgd (Rao and others, ICLR 2021).

Not tried (publishers, assumed blocked): https://www.nature.com/articles/376307a0 (Bray 1995); https://www.science.org/doi/10.1126/science.ade2574 (Lin and others); https://mdpi.com/1099-4300/24/7/884 (Marshall and others, *Entropy*); the *Nature* 2023 assembly paper; Hofmeyr in *BioSystems* (DOI 10.1016/j.biosystems.2021.104463).

Wikipedia articles that returned an error page and may not exist under these titles: "Protein language model", "ESMFold", "Walter Fontana", "The Music of Life", "Chemical organization theory".

Books not opened: Walker (2024); Bray (2009); Keller (2000); Noble (2006); Rosen (1991); Louie (2009); von Neumann, ed. Burks (1966).

## 9. Placement proposal

Options, not decisions. No new page by default.

**What the site already holds.** A subject bundle on assembly theory with pages on its development, the conceptual move, the biosignature claim, the algorithmic-information debate, the mineral exchange, other reception, time as object, and extensions. Person pages for Cronin, Walker, Zenil, Kauffman, Eigen, Crick (with the sequence hypothesis and the central dogma), von Neumann (with self-reproducing automata), Deutsch (with constructor theory), Maturana, Varela, Woese, Lawvere, Mac Lane and Eilenberg. A subject page on category theory with a paragraph on higher categories. Robert Rosen is named once, on the page on definitions of life, with an outside link, which marks a call not yet made. Nothing on protein folding, Anfinsen, protein language models, the genetic-program debate, Petri nets, operads, autocatalytic-set formalisms beyond Kauffman's page, Rosen's systems, Pattee, Hofmeyr, Bray, Noble or Keller.

**Option A: update the assembly-theory bundle (smallest step, strongest backing).**
- The debate page's account stops in 2025. Checked material now available: both sides state the grammar correspondence (Abrahão 2024; Masierak 2026; Flamm 2025; Siebert and Walker 2026); the index is NP-complete to compute; compression algorithms are used as bounds by Walker's own group.
- The development page's sequence could take the 2025–26 papers: Flamm, Merkle and Stadler (hypergraphs, retrosynthesis, graph rewriting); Jirasek and others (peptides and proteases); Cronin and Walker, "The Physics of Causation", with Moriarty's comment as reception; Siebert and others; Yeddanapudi and others.
- All of this is field material in the field's voice and needs no new page.

**Option B: a neutral home for "the makers are made".** The loop has a long, contested literature of its own: von Neumann, Rosen, Pattee, Kauffman and the RAF formalism, Fontana and Buss, Hofmeyr, Montévil and Mossio, constructor theory. It could be a page under the life subject (organisational closure, or closure to efficient causation) or a section of an existing page. It would need the [U] items on Rosen, Hofmeyr and Montévil and Mossio opened first.

**Option C: a neutral home for sequence, fold and function.** Crick, Anfinsen, Levinthal, the exceptions, the genetic-program debate, and protein language models as the machine case. Possibly under life, possibly its own subject. Most of the primaries were blocked this round, so this option waits on sources.

**Option D: the coloured reading stays off the neutral pages.** The comparison with compiled algorithms, language games and levels is the position's own reading. It belongs in a post or on the position's own side, backed by whatever A, B and C put on the neutral layer first.

**Person pages: proposals only, for discussion.**
- *Robert Rosen.* The case: principal of relational biology, the earliest sustained use of category theory in biology, and the plainest formal statement of the producer-as-product loop. Against: his mathematics is disputed and the primary texts were not opened. A slug would need care: the site's other Rosens are Nathan Rosen (in the Einstein, Podolsky and Rosen argument) and Walter G. Rosen.
- *Howard Pattee*, *Jan-Hendrik Hofmeyr*, *Walter Fontana*, *Peter Stadler*, *Dennis Bray*, *Denis Noble*, *Evelyn Fox Keller*, *Christian Anfinsen*, *John Baez*: each would come only with a subject from option B or C, and most as outside links. Collision to note: the site's existing "Spivak" mentions are Gayatri Chakravorty Spivak, not David Spivak.

**Discard list.**
- The withdrawn "assembly algebras" paper (Ribas, 2026).
- "Assembly theory uses 2-categories", in any form: not found.
- "Higher-order" in Jirasek and others as evidence of higher structure: it means longer-range enzyme specificity.
- Priority framings: von Neumann "anticipating" DNA, Rosen as "biology's Newton". These are reception and are not needed.
- The Wikipedia paragraph on Rosen and protein folding as a source for Rosen's view: unsourced.
- The quotation "co-ordinated program of protein synthesis" for Jacob and Monod: not confirmed by any source reached.
- Ologs for protein materials (Spivak, Giesa, Wood, Buehler) as a treatment of folding: it is about material hierarchy, not folding.
- The detail of the Moriarty and Cronin–Walker exchange on units of time: a dispute over a derivation, reported in one line and no further.
