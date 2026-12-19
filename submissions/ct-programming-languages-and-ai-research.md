# Category theory of programming languages, and AI programming now — research note

Research round, 2026-12-19, for the capture `submissions/language-games-across-the-stack.md` (Jules's proposal [A]: look at programming languages and at AI programming, and apply category theory to language tools; Claude's category-theory lenses [S] in its § 1). Two parts: A, the established category theory of programming languages; B, AI programming in 2025–2026.

**Marks.**
- **[C]** checked against a source opened in this round, named by its key in the source list (P, B or K numbers; arXiv as A:number, "abs" = abstract page only, "full" = full text read). "As stated in P…" means the wording was read in that secondary source, not in the primary.
- **[U]** unverified. "[U, search]" = a search summary said so, the source was not opened; "[U, memory]" = not even that.
- **Reading:** my own inference from checked material. No source claims it.

**Not repeated here.** The parallel note `submissions/language-games-across-the-stack-research.md` (same day) holds: Cousot and Cousot 2002 in full, the verdict on the capture's § 4 conjecture, compilation-as-translation history (Nofre, Priestley and Alberts), decompilation and interpretability of code models. `submissions/ai-binary-modification-research.md` holds models at IR, assembly and binary level, Rattle's threat model and the October 2026 binary-level proofs. `submissions/programming-languages-practice-research.md` holds Jin and Rinard (meaning from programs) and the philosophy of computer science. This note adds to them and points to them.

**What the site already holds** (checked 2026-12-19). The category theory hub, "Logic and computer science": quantifiers as adjoints (Lawvere), Curry–Howard–Lambek with cartesian closed categories, Moggi's monads, Wadler, Haskell's IO with its library's own wording. Machine-learning paragraph: lenses and parametrised maps for gradient learning. *What is category theory?*: homotopy type theory, univalence, cubical type theory, Lean's equality. *Probability and entropy*: Giry, Markov categories, quasi-Borel spaces for probabilistic programs. Not on the site: denotational semantics, full abstraction, compiler correctness, abstract interpretation, bidirectional lenses, proof assistants as practice, coding agents, vericoding. No person page for Moggi, Wadler, Leroy, Cousot, Pierce, Janssen, Montague, Lambek. Collisions: `peirce` is C. S. Peirce (not Benjamin Pierce); "Janssen" on the Ostrom page is Marco Janssen (not Theo Janssen); `kelly` is the psychologist; "Scott" in Lambek and Scott is Philip J. Scott, not Dana Scott.

---

## Headlines

1. **The field already has a precise answer to "what are the concept differences between languages".** Two programs are the same when no context can tell them apart (observational equivalence). A compiler is *fully abstract* when it preserves and reflects that sameness. Back-translation fails when "the source language is not strong enough to embed an encoding of the target language" (§ A2). Reading: a concept difference between two games is formalised as a difference in what their contexts can observe.
2. **Compiler correctness is a commuting diagram, and has been since 1973** (Morris; CompCert; Rattle 2026). Janssen (1998) shows the same diagram defines correct translation across compilers, database view updates, logic embeddings, machine translation of natural language and Montague semantics, and argues that the right arrow runs *back*, from target meanings to source meanings (§ A4). Rattle's backend theorem runs the same way: each run of the executable corresponds to a run of its MIR.
3. **The capture's first two lenses are established; the last two are SPLectrum's own.** Commuting square: established. Galois connection between program text and semantics: established (Cousot 1979, 2002; adjunctions; Lawvere's syntax–semantics adjointness), but not between binary and source. Enriched category of code from a model's continuations: nothing found. Formal concepts on code: exist since the 1990s on structural tables (procedures × global variables), never on distributional token tables or across the stack (§ C).
4. **Coding agents are strong and hard to measure.** SWE-bench Verified is saturated (97% by 1 September 2026) and contaminated by OpenAI's own audit; its successor SWE-Bench Pro has about 30% broken tasks. METR (20 November 2026): models "usually match or outperform skilled humans" on its coding tasks, but show "worse judgment than human experts" where feedback is unclear (§ B1).
5. **Verified code by models is a fast-moving gap, not a solved problem.** Specifications and proofs are the bottleneck: 97.51% natural language to code, 13.82% proofs, 6.76% end to end (VeriContest, NeurIPS 2026). "Verified" can be vacuous: 99.1% verifier acceptance, 1.9% bound to the spec (§ B2). Rattle's AnTT is a cubical type theory "designed for large-scale verification projects consisting primarily of agent-authored code".
6. **Nobody applies the Bradley–Terilla construction, or formal concepts, to code distributions.** Checked by targeted arXiv searches and by the citation lists of the three Bradley–Terilla–Vlassopoulos–Gastaldi papers. The nearest works use category theory as vocabulary for code-model evaluation (CatCode) or profile formal objects by behaviour (Berlioz and Melliès, equational theories) (§ B4).

---

## A. The established category theory of programming languages

### A1. Curry–Howard and Lambek

- The site holds the headline. Added wording, from Wadler: "One key to the correspondence between logic and computation is the study of category theory. Both simply-typed lambda calculus and intuitionistic natural deduction correspond to the notion of a cartesian closed category" [C, P1 § 5]. Howard's correspondence pairs "the propositional connectives &, ∨, ⊃" with "the computational types ×, +, →", and proposes the quantifiers correspond to "what we now call dependent types" [C, P1 § 3]. On systems found twice (Girard and Reynolds; Hindley and Milner): "the same system arising in two different contexts argues that here the correct word is 'discovered'" [C, P1 § 3].
- **Lens for concepts across layers:** strong at the type level, narrow in scope. It is an exact translation between two games (proofs and programs) that keeps all structure. It says nothing about compiling to machine code. Reading: it is the clean case of two games with one structure, the opposite of compilation, where structure is lost.

### A2. Denotational semantics and full abstraction

- Denotational semantics, from Strachey and Scott in the early 1970s, gives programs mathematical objects as meanings; "semantics should be compositional: the denotation of a program phrase should be built out of the denotations of its subphrases" [C, P2]. The scheme "is general": "One can work with a different category instead" — games for game semantics, sets for simple languages, "the Kleisli category for a monad" for side effects, a functor category for state [C, P2]. "Conventional denotational semantics can be seen as the interpretation of programming languages into the internal language of the category of domains" [C, P2].
- Adequacy: "All observably distinct programs have distinct denotations". Full abstraction: "All observationally equivalent programs have equal denotations" [C, P2]. Full abstraction for PCF was "for a long time, a big open question", "mostly resolved in the 1990s with the development of game semantics" and logical relations [C, P2].
- **Fully abstract compilation.** "A compiler is fully-abstract if the compilation from source language programs to target language programs reflects and preserves behavioural equivalence"; this limits "the power of an attacker interacting with the program in the target language to that of an attacker interacting with the program in the source language". The usual proof back-translates target contexts into source contexts, which "is problematic when the source language is not strong enough to embed an encoding of the target language" [C, P3 abs]. Word test: "back-translation" is the field's own term.
- **Lens:** the strongest one found for Jules's question. Reading: "same behaviour" is relative to the observing contexts of a game. Assembly contexts can observe what C contexts cannot (memory layout, timing), so two C programs that are the same in C can differ in assembly. The concept sets differ by what each game lets you observe. This sharpens the capture's § 1 [S] "behaviour is a fixed referent": behaviour is fixed only once the level of observation is fixed (Cousot's αO in the parallel note says the same).

### A3. Moggi's monads, and their uptake

- The site holds the headline (1989, 1991; Wadler; Haskell IO since 1996). From the paper: "we distinguish the object A of values (of type A) from the object TA of computations (of type A), and take as denotations of programs (of type A) the elements of TA". "We call T a notion of computation". His examples: partiality, nondeterminism, side-effects, exceptions, continuations, interactive input and output [C, P4 § 1]. The motive: βη-conversion "wipes out completely behaviours like non-termination, non-determinism or side-effects, that can be exhibited by real programs" [C, P4 introduction]. "Category theory comes, logically, before the λ-calculus" [C, P4, his quotation marks].
- **Lens:** usable. Reading: a monad names one kind of effect as one concept, and the same concept is spelled differently per layer: an exception type in a source language, an error code in C, a flag and a jump in assembly. A small exercise can follow one effect down (exercise 4).

### A4. Compiler correctness as a commuting diagram

- **Morris 1973.** Patterson and Ahmed: Morris gave "a compiler correctness theorem that is essentially indistinguishable from what showed up in CompCert more than 30 years later: the theorem says the 'meaning' of the program after compilation should be essentially the same as the 'meaning' of the original source program"; it and CompCert's are about "compiling whole programs", and theorems for linking with other code are "a more muddled world" [C, P5 § 1]. Morris's own paper was not opened [U].
- **Janssen 1998** ("Algebraic translations, correctness and algebraic compiler construction", *Theoretical Computer Science* 199, 25–56 [C, Crossref]; author version read [C, P6]). In every field he surveys, correct translation "can be defined as the commutativity of some diagram which connects languages, translation and meanings" [C, P6 abstract]. His fields: compilers, view updates in databases, concurrent languages, logic into logic, natural language into natural language (the Philips Rosetta system), natural language into logic (Montague grammar) [C, P6 §§ 2–11]. Algebraic compiler construction has "at least five different versions" of correctness [C, P6 § 1]. He argues for Morris's: "for a correct compilation there has to be a decoding mapping Dec: SemTL → SemSL such that diagram 3 commutes". His example: a target that throws away the signs of numbers commutes under the forward (encoding) definition, but no decoding exists, "and this is in accordance with the intuition" [C, P6 § 3]. His conclusion quotes Montague's "Universal Grammar" "in which I made two adaptations": "There is in my opinion no important theoretical difference between natural languages and the artificial languages of logicians and computer scientists" [C, P6 § 14]. Word test: the line as printed is Janssen's adaptation; the italics marking his changes are lost in the text layer, so Montague's own wording is [U].
- **CompCert** (Leroy). Semantic preservation is stated over observable behaviours (termination, divergence, going wrong, with the trace of input and output). The strict form, same behaviours both ways, "is too strong to be usable"; the one used: "S safe ⟹ (∀B, C ⇓ B ⟹ S ⇓ B)", every behaviour of the compiled code is one the source allows [C, P7 § 2.1]. The compiler runs "14 passes that go through 8 intermediate languages" [C, P7 § 3.2]. Each pass is proved by a "simulation diagram"; "The gist of a proof by simulation is the definition of the ∼ relation" between states of the two programs [C, P7 § 4.3].
- **Rattle (Anthropic, 17 December 2026).** The backend's theorem `IsCompiledFrom`: "Every fair run of the executable corresponds to a fair run of its MIR, unless the process is killed. Each thread makes the same system calls …, requests and replies come in the same order, and both runs end the same way." It "only applies to programs whose MIR can't fault" and "doesn't cover programs with foreign code"; it describes system calls "and not their effect on the world"; "Nothing bounds how long the executable takes" [C, P8 refinement README]. Its related-work list cites "The papers on CompCert and Concurrent CompCert: simulations, and relations between two memories", and Interaction Trees for MIR's semantics [C, P8 RELATED_WORK, README].
- **Reading.** Morris, Janssen, Leroy and Rattle put the arrow the same way: from the lower game back to the upper one. The target is correct when what it does can be read as something the source allows. The ∼ relation of a simulation proof is an explicit dictionary between the states of two games: the formal form of "how a concept translates". Rattle's README does not draw a commuting square; the square is the field's picture, not Rattle's words. Whole-program scope (Patterson and Ahmed) is also Rattle's ("no foreign code").
- Categorical treatment: Morris and the ADJ group (Thatcher, Wagner, Wright, 1980) worked with algebras and homomorphisms (initial-algebra semantics) [U, search; as described in P6 § 3]. No dedicated categorical account of compiler correctness was opened.

### A5. Abstract interpretation and Galois connections

The parallel note has the core (closure operators from a Galois connection; Cousot 2002's "decompilation" of a semantics; no link to formal concept analysis found). Additions:
- **Cousot and Cousot 1979** (POPL, § 5.2, p. 272), read from a rendered page image of the scan: the approximation operator ρ, sending each assertion to its least upper approximation in the chosen set Ā, "is an upper closure operator (that is ρ is isotone …, extensive … and idempotent)", and ρ(A) = Ā [C, P9]. So the abstract domain is exactly the set of fixed points of a closure. This closes the parallel note's open check 2.
- **Galois connections are adjunctions between ordered sets** [C, P10]. Lawvere's "very general comment" that "syntax and semantics are adjoint" (theories against classes of models, Mod and Th) [C, as stated in P10, citing Lawvere, "Adjointness in foundations", 1969].
- **A categorical form.** Katsumata, Rival and Dubut (MFPS 2023) give "a functorial approach to abstract interpretation": "interpretations are expressed as oplax functors in the category of posets, and abstraction relations between interpretations are expressed as lax natural transformations representing concretizations", with examples "from monadic semantics" [C, A:2309.08822 abs]. Darais and Van Horn add "monadic structure to Galois connections to control a 'specification effect'", for use in proof assistants [C, A:1511.06965 abs].
- **Lens:** established between program text and semantics, not between two languages' texts (parallel note's verdict stands). Reading: adjointness is the category-theoretic name of the round trip the capture's § 4 wanted; the site's nucleus (Isbell conjugation) is its enriched form. The mathematics is one family; the application to compile and decompile is not made.

### A6. Dependent type theory and proof assistants

- Rocq (formerly Coq) "works within the theory of the calculus of inductive constructions" [C, P11 Rocq]. Lean is "a proof assistant and a functional programming language", begun in 2013 by Leonardo de Moura; Lean 4 (2021) produces C code [C, P11 Lean]. CompCert is "verified in Coq" [C, P1 § 3]. Seely's "Locally Cartesian Closed Categories and Type Theory" (1984) is the standard categorical model of dependent types [C, title in P12 bibliography; content U, memory].
- **AnTT** (Rattle's proof assistant): "a proof assistant implementing predicative Cartesian cubical type theory"; it "supports indexed and higher inductive types and univalence with computational content. Classical axioms, such as LEM, can be opted into on a project-by-project basis"; it "is designed for large-scale verification projects consisting primarily of agent-authored code" [C, P8 antt/README]. Rattle's README: "Nearly all of Lean's Mathlib" translated into AnTT, "over 230,000 theorems" [C, P8 README].
- **Lens:** the language in which a concept is carried down as a contract (capture § 3, "carried down as a contract"). Reading: the site's homotopy-type-theory paragraph now has a working case. Univalence, until now a foundations topic on the site, sits in a proof assistant built for agents writing verified code.

### A7. Lenses and bidirectional transformations

- Foster, Greenwald, Moore, Pierce and Schmitt (*TOPLAS*, 2007): lenses "map a 'concrete' tree into a simplified 'abstract view'; in the other [direction], they map a modified abstract view, together with the original concrete tree, to a correspondingly modified concrete tree" [C, P13 abstract]. The laws: GetPut ("if we get some abstract view a from a concrete view c and immediately putback a … we must get back exactly c") and PutGet ("the putback function must capture all of the information contained in the abstract view") [C, P13 § 3.2]. "The difficulty of the view update problem springs from a fundamental tension between expressiveness and robustness" [C, P13 § 1]. Year from the PDF's copyright line [C].
- Categorical: lenses, prisms and traversals are instances of "optics"; Riley gives the general construction and "a general definition of 'lawfulness'" [C, A:1809.00738 abs]. Janssen treats view update as one of his translation fields [C, P6 § 7].
- **Lens:** a good fit for decompile–edit–recompile. Reading: the binary is the concrete side, the decompiled source the view; an edit to the view must be put back into the binary. GetPut asks whether decompiling and recompiling an unedited function gives the same binary (or the same behaviour); PutGet asks whether the edit survives. Nobody was found stating this for decompilation [U, search: no result].

### A8. Probabilistic programming

- The site holds quasi-Borel spaces. From the abstract: "the category of measurable spaces is not cartesian closed"; quasi-Borel spaces "form a cartesian closed category and so support higher-order functions" [C, A:1701.02547 abs, LICS 2017]. No addition proposed; the lens on language layers is weak here.

---

## B. AI programming now (2025–2026)

### B1. Coding agents and how good they are

- **SWE-bench Verified is retired.** Vals AI, updated 1 September 2026: top three at 97.00%, 96.40%, 96.20%; "Since performance on this benchmark has saturated, we no longer run this benchmark on new model releases" [C, B1]. OpenAI, 23 February 2026: at least 59.4% of an audited hard subset "have flawed test cases that reject functionally correct submissions", and "all frontier models we tested were able to reproduce the original, human-written bug fix … or verbatim problem statement specifics for certain tasks"; "we have stopped reporting SWE-bench Verified scores" [C, B2a].
- **Its successor has the same problem.** OpenAI, 8 July 2026: on SWE-Bench Pro's public split, "frontier models improved from a pass rate of 23.3% to 80.3% in eight months"; an audit estimates "~30% of SWE-bench Pro tasks are broken" (overly strict tests, underspecified prompts, low-coverage tests, misleading prompts) [C, B2b].
- **Harder agent tasks.** Terminal-Bench 4.1, 17 December 2026: best 71.72% [C, B1]. Vals' harness study (9 December 2026): "Harness barely matters for accuracy on strong models" (within about 6 points), but cost per test varies up to 2.4 times [C, B1].
- **METR, 20 November 2026** (models up to "Opus 5.5 and GPT-6 Astra"): "Models usually match or outperform skilled humans on our coding and optimization tasks"; "On our tasks which require choices in the absence of clear empirical feedback, AI agents appear to have worse judgment than human experts"; time horizons "doubling roughly every 3.6 months" on the combined suite; model judges "overestimate an output's quality when the output is made by a similarly strong or stronger model" [C, B3].
- **Caveats, in the sources' words:** contamination and flawed tests (B2); "current public evidence is insufficient to rule out drastic AI R&D acceleration" alongside wide uncertainty (B3). Model names and scores here are as listed by Vals and METR; they change weekly.

### B2. AI and formal verification

- **Benchmarks.** Vericoding (Bursuc and others, September 2025): 12,504 specifications in Dafny, Verus and Lean; "27% in Lean, 44% in Verus/Rust and 82% in Dafny"; "pure Dafny verification from 68% to 96% over the past year" [C, A:2509.22908 abs]. AlgoVeri (ICML 2026): 77 algorithms under identical contracts in all three; Dafny 40.3%, Verus 24.7%, Lean 7.8% for one model; "language design affects the refinement trajectory: while Dafny allows models to focus on logical correctness, Verus and Lean trap models in persistent syntactic and semantic barriers" [C, A:2602.09464 abs]. VeriContest (NeurIPS 2026): "97.51% on natural-language-to-code generation, but only 57.16% on specification generation, 13.82% on proof generation, and 6.76% end-to-end" [C, A:2605.08553 abs].
- **Verified is not the same as right.** VerifyThisBench (NeurIPS 2026): "verification only guarantees correctness with respect to the generated specification, not the original intent"; six models produced 42 intent-aligned solutions across 1,078 tool–task pairs [C, A:2505.19271 abs]. "Verified but Vacuous" (November 2026) separates verifier acceptance, spec binding and spec fidelity: "99.1% verifier acceptance" on HumanEval with "only 1.9%" carrying a certificate bound to the spec [C, A:2611.05590 abs]. Valauskas on Rattle says the same in one line (ai-binary note, S31).
- **Systems.** AutoVerus (OOPSLA 2025): LLM agents writing Verus proofs, "correct proof for more than 90%" of 150 tasks [C, A:2409.13082 abs]. Goedel-Code-Prover (COLM 2026): an 8B model, "62.0% prove success rate" on 427 Lean code-verification tasks [C, A:2603.19329 abs]. Autoform-Hard (Vals, 9 December 2026): formalising graduate mathematics in Lean 4, best 91.07% [C, B1]. Rattle and the October 2026 binary-level proofs: see the ai-binary note.
- **Reading.** Across these, the hard part is the specification, the human-facing statement of a concept. AlgoVeri's finding is a language-game finding in the field's own terms: the same contract, posed in three verification languages, is not equally sayable.

### B3. Models at IR and assembly level

Covered in the ai-binary note (six kinds of work; SuperCoder; LLM Compiler; decompilers) and the parallel note (§§ 1, 4–6; Chacón Sartori's direct binary editing). Nothing to add here.

### B4. Category theory applied to code models or their representations

- **CatCode** (Lin, Yao and Yuan, 2024): "we propose using category theory as a framework for evaluation". Code categories per language "contain all executable code in a certain language"; an object "contains infinitely many programs, with the same running outcome for each valid input"; morphisms are "necessary edits to convert a function to another"; "functors between two categories represent code translation", and functors between code and natural language represent generation and explanation [C, A:2403.01784 full § 2]. Reading: category theory as vocabulary for an evaluation set; objects are behaviour classes, as in Cousot's programs "up to" semantic equivalence. No enrichment, no probabilities.
- **Mahadevan** (2025), on natural language, not code: equivalent rephrasings "each generates a non-isomorphic arrow in the LLM Markov category", so he uses "categorical homotopy techniques to capture 'weak equivalences'" [C, A:2508.10018 abs]. Reading: code is where this has a ground truth. Behaviourally equivalent programs are the weak equivalences, and they can be checked by running them.
- **Berlioz and Melliès** (2026): a "latent space of equational theories where each equational theory is located … by its statistical behavior with respect to a large sample of finite magmas" [C, A:2601.20759 abs]. Reading: the nearest thing to a profile in the Yoneda sense for formal objects. Theories are profiled by models, not by text continuations. It cites the 2024 *Notices* article [C, K1].
- **Formal concepts and model embeddings, natural language only.** Xiong and Staab (ICLR 2025): a masked model's objective "implicitly learns a formal context" from which a concept lattice can be reconstructed [C, A:2504.08778 abs]. Xiong (ICLR 2026), the "Lattice Representation Hypothesis": linear attribute directions "induce a concept lattice", tested on WordNet [C, A:2603.01227 abs]. Neither is about code.
- **Formal concepts on code, no model.** Snelting (1998): "Concept analysis transforms any relation between 'objects' and 'attributes' into a complete lattice"; "The relation can always be reconstructed from the lattice, hence concept analysis is similar to Fourier analysis" [C, P14a]. Lindig and Snelting (ICSE 1997): "By analysing the relation between procedures and global variables, a so-called concept lattice is constructed", to find module candidates in legacy Modula-2, Fortran and Cobol [C, P14b]. This upgrades the parallel note's [U, memory] on this line.
- **Other categorical work on languages, no model.** Melliès and Zeilberger: type refinement systems satisfy "an Isbell-style duality" [C, A:1501.05115 abs]. Kohútová, Steingartner and Novotný (2026): "a general categorical model of state transformations", relating paradigms "via structure-preserving mappings" [C, K2, Crossref abstract].
- **Not found: the Bradley–Terilla construction or the nucleus applied to code.** arXiv searches ("enriched category" with code; Isbell with programs; formal concept analysis with code and language models; category theory with code generation or translation) returned nothing of the kind [C, K3, searches run 2026-12-19]. Citations checked: of 49 papers citing the 2021 enriched-category paper, 8 citing the 2025 magnitude paper and 13 citing the 2024 *Notices* article, none applies the construction to code [C, K1]. One citing paper is about code models (Velasco, ICSE 2024 companion, "Beyond Accuracy"); its use of the citation was not checked [U]. "Not found" is not "does not exist".

---

## C. The capture's [S] lenses: established or SPLectrum's own

| Lens (capture § 1) | Status |
|---|---|
| A correct compiler as a commuting square | **Established** (Morris 1973; CompCert; Janssen 1998 across fields). Refinement: the accepted arrow runs back from target to source (decoding; backward simulation); whole programs only. Rattle's own wording is "corresponds to a fair run of its MIR", not "commuting square". |
| Abstraction and decompilation as a Galois connection | **Established between text and semantics** (Cousot 1979 closure; Cousot 2002, where "decompilation" means semantics to text). **Not established between binary and source** (parallel note). Category-theoretic form: adjunction; Katsumata, Rival and Dubut (2023). |
| Enriched category of code from continuation probabilities; source against assembly | **SPLectrum's own.** Nothing found. Nearest: CatCode (vocabulary only), Berlioz and Melliès (profiles of formal theories), Mahadevan (weak equivalences, natural language). |
| Formal concepts from code-token tables, checked against semantics | **SPLectrum's own in this form.** FCA on code exists (Snelting, Lindig, from the 1990s) on structural tables in source code. Distributional token tables, model probabilities and the source/assembly comparison are not found. |
| Behaviour as a fixed referent (§ 1 [S]) | **Established with a qualifier:** observational equivalence is relative to the contexts a language offers; full abstraction measures the difference (§ A2). |

---

## D. Hands-on exercise ideas (options)

Each is small, runs on a laptop, and can be checked against semantics by execution.

1. **The square by hand.** An expression language (numbers, +, ×, let) compiled to a stack machine, in Python or Lean. Test `eval(e) = run(compile(e))` on random expressions; then write Janssen's decoding map from machine states back to values and check the square commutes. Repeat with a model-written compiler and a deliberately lossy one (Janssen's sign example).
2. **Two lattices of the same programs.** Take 30–50 small functions. Table A: functions × behavioural attributes found by running them (terminates on the test range, monotone, idempotent, commutative, preserves length). Table B: functions × syntactic attributes (uses a loop, recursion, a conditional jump, a vector instruction), read from source and from `-O0` and `-O2` assembly. Compute the concept lattices. Prediction to check: the behavioural lattice is identical across the stack; the syntactic lattices differ. Which source concepts have an assembly counterpart becomes a table of matches.
3. **Lindig–Snelting across the stack.** A small C program: procedures × global variables from the source, and functions × data addresses from `objdump` of the binary. Compare the two lattices. Does module structure survive compilation?
4. **One effect down the stack.** Moggi's exceptions: the same failure path in Haskell (`Either`), C (error codes) and assembly (flag and branch). Trace which instructions carry the concept; check the paths agree by running inputs that trigger it.
5. **Lens laws for decompile–edit–recompile.** Use a decompiler (or a model) as get and recompilation as put. Test GetPut (no edit: same bytes, or same behaviour on fuzzed inputs) and PutGet (an edit survives the round trip). Report which law fails and how often.
6. **A token-by-context table for code.** The language page's Wikipedia-characters experiment, run on a small corpus of Python and of its compiled assembly: left and right context counts, thresholded, formal concepts computed. Check the classes against known roles (keywords, registers, opcodes with the same effect). The step from counts to a model's continuation probabilities is the Bradley–Terilla step; doing it with a small open code model is the larger version.
7. **Vacuity check on a verified function.** Ask a model for a Dafny or Verus function with spec and proof; then check the three surfaces of "Verified but Vacuous" by hand and with tests.

---

## Open checks

1. Morris 1973 and Thatcher, Wagner and Wright 1980: open the papers if a page states the diagram's history (P5 and P6 used instead).
2. Montague's own wording of the "Universal Grammar" line (Janssen adapted it).
3. Leroy's paper as published (CACM 52(7), 2009 [U, memory]); the PDF read has "Copyright 2008 ACM".
4. Wadler's "Propositions as Types" as published (CACM 58(12), 2015 [U, memory]); the PDF read is the online version.
5. Seely 1984, if a page states what locally cartesian closed categories model.
6. Velasco 2024: how it uses the Bradley–Terilla citation.
7. Vals AI and METR figures: re-read on the day of any page that cites them.
8. Whether any categorical account of compiler correctness exists beyond the algebraic one (Hutton and Bahr's calculated compilers [U, memory] are a candidate).

## Sources opened

- **P1** Philip Wadler, "Propositions as Types", online version PDF, homepages.inf.ed.ac.uk.
- **P2** English Wikipedia, "Denotational semantics", wikitext, 2026-12-19.
- **P3** Devriese, Patrignani, Piessens and Keuchel, "Modular, Fully-abstract Compilation by Approximate Back-translation", *LMCS* 13(4), 2017, A:1703.09988 abs.
- **P4** Eugenio Moggi, "Notions of computation and monads", PDF mirror at cs.cmu.edu (pp. 1–3).
- **P5** Daniel Patterson and Amal Ahmed, "The Next 700 Compiler Correctness Theorems (Functional Pearl)", *PACMPL* 3 (ICFP), 2019, author PDF (§ 1).
- **P6** Theo M. V. Janssen, "Algebraic translations, correctness and algebraic compiler construction", author PDF at phil.uu.nl; Crossref record (TCS 199, 1998, 25–56).
- **P7** Xavier Leroy, "Formal verification of a realistic compiler", author PDF at xavierleroy.org.
- **P8** `github.com/anthropics/rattle`: README.md, rattle/README.md, rattle/compiler/backend/refinement/README.md, rattle/RELATED_WORK.md, antt/README.md (raw files, 2026-12-19).
- **P9** Patrick and Radhia Cousot, "Systematic design of program analysis frameworks", POPL 1979, scan at di.ens.fr; pp. 271–272 read as rendered images.
- **P10** English Wikipedia, "Galois connection", wikitext; also "Abstract interpretation", "Formal concept analysis", "Closure operator", "Bidirectional transformation", "Cartesian closed category".
- **P11** English Wikipedia, "Rocq", "Lean (proof assistant)", wikitext.
- **P12** *Stanford Encyclopedia of Philosophy*, "Category Theory", bibliography.
- **P13** Foster, Greenwald, Moore, Pierce and Schmitt, "Combinators for Bi-Directional Tree Transformations", *TOPLAS* author PDF.
- **P14** (a) Gregor Snelting, "Concept Analysis — A New Framework for Program Understanding", PASTE 1998, PDF; (b) Christian Lindig and Gregor Snelting, "Assessing Modular Structure of Legacy Code Based on Mathematical Concept Analysis", ICSE 1997, author PDF.
- **P15** Cousot and Cousot, POPL 2002, author PDF (as in the parallel note, re-opened).
- **B1** Vals AI benchmark pages: SWE-bench Verified (updated 1 September 2026), Terminal-Bench 4.1 (17 December 2026), Harness Benchmark (9 December 2026), Autoform-Hard (9 December 2026).
- **B2** OpenAI: (a) "Why we no longer evaluate SWE-bench Verified", 23 February 2026; (b) "Separating signal from noise in coding evaluations", 8 July 2026.
- **B3** METR, "AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure", 20 November 2026 (overview).
- **K1** Semantic Scholar API citation lists for arXiv 2106.07890, 2501.06662 and DOI 10.1090/noti2868.
- **K2** Crossref records for 10.2478/jamsi-2026-0004 (with abstract) and 10.1145/3639478.3639815 (no abstract).
- **K3** arXiv search (web and API) runs, 2026-12-19.
- arXiv abstracts: 1501.05115, 1511.06965, 1701.02547, 1809.00738, 2309.08822, 2404.11624, 2409.13082, 2503.22625, 2504.08778, 2505.19271, 2508.10018, 2509.22908, 2601.20759, 2602.09464, 2603.01227, 2603.19329, 2605.08553, 2608.26465, 2611.05590; full text 2403.01784.

## Blocked or not opened

- Moggi's own host (dibris.unige.it) did not answer; a mirror was used. Cousot 1977 and 1979 are scans with no text layer (1979 read as images, two pages only).
- arXiv's API rate-limited mid-round (HTTP 429); arXiv's web search was used instead. Semantic Scholar rate-limited once.
- Not opened: Morris 1973, Thatcher–Wagner–Wright 1980, Seely 1984, Lambek and Scott, the Dragon Book, Hutton and Bahr, the HAL and swebench.com leaderboards, the trade press on Rattle.

## Placement options (options, not decisions)

1. **Category theory hub, "Logic and computer science".** One or two sentences: denotational semantics (compositional meanings in a category; full abstraction as the test), and compiler correctness as a commuting diagram (Morris 1973 to CompCert to Rattle 2026). The hub is itself the backing layer for these; sources P2, P5, P7, P8.
2. **A category-theory piece on programming languages**, parallel to *Category theory of language*: Curry–Howard–Lambek, denotational semantics and full abstraction, monads, compiler correctness, abstract interpretation as adjunction, lenses. Only if the stack strand becomes territory the hub cannot hold (the pillar test). Not proposed by default.
3. ***What is category theory?*, homotopy type theory paragraph.** One clause: Rattle's AnTT implements cubical type theory with univalence and is built for agent-authored verification. Research preview; wait-and-see is reasonable.
4. **Language section, software page** (`docs/language/types/software/`). Janssen's single notion of correct translation across compilers, view updates, machine translation and Montague grammar fits beside the parallel note's history of "translation" (its option 1). It also meets the Benjamin post (*Brot* and *pain*) as the formal counterpart: translation as a commuting diagram, and when one cannot exist.
5. **The capture.** Update § 1's lens line with § C above; § 1's "behaviour is a fixed referent" with the full-abstraction qualifier; § 3 "carried down as a contract" with Rattle's `IsCompiledFrom` and AnTT.
6. **The machine-language experiment** (`plan/small-model-experiments/machine-language-experiment.md`): exercises 1, 2 and 5 are direct candidates.
7. **Person pages: none proposed.** Moggi, Wadler, Leroy, the Cousots, Pierce, Janssen and Montague are principals of fields the site does not yet lean on. Lambek, already twice on the site with an external link, is the one whose weight could grow if option 2 is taken; a collaborative call then.

## Discard list

- Per-model benchmark rows beyond the top scores; cost and token columns.
- METR's appendices (swarms, lifecycle cost, IRT details).
- Token Space (Pan, A:2404.11624): a 125-page single-author framework, not about code distributions.
- Maeda, Seiller and Oseki (A:2608.26465): Kan extensions on a natural-language benchmark; no code.
- Rattle's Mathlib and Riemann-hypothesis demos (already discarded in the ai-binary note).
- Game semantics, logical relations and session types beyond one mention each.
- The 2025 "Challenges and Paths Towards AI for Software Engineering" survey (A:2503.22625): a task taxonomy, abstract only, no figures used.

## Cold check (2026-12-19)

A second researcher re-opened the sources (arXiv abstracts, the Janssen author PDF at phil.uu.nl/ozsl, the five Rattle README files, the Cousot 1979 scan rendered as images, the Vals, OpenAI and METR pages, the Snelting and Lindig PDFs, CatCode in full, Semantic Scholar citation lists). The priority [C] facts hold: the Devriese et al. sentence, Janssen's fields, five versions, decoding map and sign example, the `IsCompiledFrom` and AnTT wording, Cousot's Theorem 5.2.0.2 on p. 272, the Vals, OpenAI and METR figures and quotes, the VeriContest, AlgoVeri, vericoding, VerifyThisBench and "Verified but Vacuous" figures, CatCode § 2, Snelting and Lindig. These corrections apply over the note:

- **Headline 1, "fails".** Devriese et al. say back-translation "is problematic" when the source is too weak, and the paper's point is that an *approximate* back-translation solves it (its example: STLC to ULC, no recursive types in the source). Write "is problematic", and say the paper gets round it.
- **Headline 2, "the same diagram", "since 1973".** Janssen: correctness "can be defined as the commutativity of *some* diagram" (abstract); the diagrams differ by field (view update adds T(u;u⁻¹) = 1, diagram 8). Write "a commuting diagram in each field". History: Janssen finds Morris's diagram "in earlier publications (Burstall & Landin (1969) and Milner & Weyrauch (1972))" (§ 4), and Patterson and Ahmed (P5 § 1) open with McCarthy and Painter's "seminal 1967 paper". Morris 1973 is the theorem P5 compares to CompCert, not the start. Janssen also calls Morris's notion "the oldest one" and "not the standard choice" (Thatcher et al. 1979 is), worth keeping if a page states the direction.
- **Janssen, omission.** § 8 (concurrent languages, Shapiro 1991) reports "many negative results: concurrent languages for which no embedding is possible": the formal case of a translation that cannot exist, which placement option 4 wants. Source note: the PDF read is a 2004 TeX build that calls itself the article with "preliminary version: Janssen (1998)"; section numbers are safe, page numbers are not the TCS pages.
- **Quotes that differ from the source.**
  - Rattle: "no foreign code" (§ A4 reading, § C) is not Rattle's wording; it says the theorem "doesn't cover programs with foreign code". Drop the quotation marks or quote it as found.
  - Wadler: Howard proposes the quantifiers "correspond to new types that we now call dependent types", not "what we now call dependent types".
  - Wikipedia (P2): "this is a general scheme for compositional denotational semantics", not "is general".
- **Moggi, attribution.** "category theory comes, logically, before the λ-calculus" is a view Moggi quotes, in the sentence after "The methodology outlined above is inspired by [Sco80]", with footnote 1 quoting the same source. It is a quotation of Scott (1980) as Moggi presents it, not Moggi's own line. Scott's own wording is [U].
- **Headline 3 and § C, Cousot 1979.** The 1979 closure ρ acts on assertions (sets of states): a Galois connection between concrete and abstract *properties*, not between program text and semantics. "Text and semantics" is Cousot 2002. Credit them apart.
- **Headline 5, AnTT.** It is "a proof assistant implementing predicative Cartesian cubical type theory", not "a cubical type theory"; "Research preview. Not maintained" heads its README.
- **Headline 5, figures need their scope.** VeriContest: the four figures are "the strongest model" of ten, on Rust with Verus only. "Verified but Vacuous": 99.1% and 1.9% are one pipeline (a reproduction of Li et al.'s Dafny-as-intermediate pipeline under Claude Opus 4.7) on HumanEval. It is an arXiv preprint (3 November 2026, no venue). As written, the headline reads as a rate for the whole field.
- **B1, omissions.** OpenAI (8 July 2026): "we retract our earlier recommendation to adopt SWE-Bench Pro". METR (20 November 2026): "We are increasingly concerned that our easy-to-run, containerized evals could overestimate real-world capabilities, due to similar RL environments becoming common in training". Both bear on "hard to measure" and belong beside the quotes kept.
- **Headline 6, overclaim.** "Nobody applies…" states as fact what the body rightly calls "not found". Write "Not found". My own arXiv searches (formal concept analysis with code models; enriched category, Yoneda or Isbell with code and language models; category theory with decompilation; concept lattice with source code) also returned nothing of the kind [C, searches 2026-12-19].
- **K1, one more code-side citing paper.** Kohútová, Steingartner and Novotný (2026), already in § B4 on its Crossref abstract, is among the 49 papers citing the 2021 enriched-category paper (Semantic Scholar). Its use of the citation is unchecked, like Velasco's. "None applies the construction to code" holds for these two only as far as their abstracts go (Velasco has no abstract). Velasco is a three-page ICSE 2024 doctoral-symposium paper (pp. 162–164); no open copy was found.
- **Nearest neighbours missed (B4, § C, exercise 6).**
  - Maeda, Torii and Hidaka, "Decomposing Co-occurrence Matrices into Interpretable Components as Formal Concepts" (Findings of ACL 2024; it cites the 2024 *Notices* article). They apply formal concept analysis to a count-based PPMI word co-occurrence matrix, and the concepts "align with interpretable categories" [C, Semantic Scholar abstract]. This is exercise 6's method on natural language, not code: list it under "formal concepts, natural language only".
  - Sharma, Pungliya, Quinn and Jannesari, "Analyzing Latent Concepts in Code Language Models" (CoCoA, A:2510.00476 abs). It clusters "contextualized token embeddings into human-interpretable concept groups" in code models, labels them with static analysis, and reports them "stable under semantic-preserving perturbations" [C, abs]. These are concepts from code tokens checked against semantics, by clustering and without lattices. It is the nearest code-side work and is not in the parallel notes.
- **Berlioz and Melliès, placement.** The abstract is machine learning and finite model theory on equational theories, with no category theory and no code. It fits B4 only through the note's own reading ("profile"), which is marked; the headline's pairing with CatCode should say so.
- **Fully abstract compilation, origin.** Wikipedia's denotational-semantics article ties full abstraction to security with a reference to Abadi, "Protection in programming-language translations" (1998 [U, memory]); this is the usual origin of the compiler sense and is not named in the note. Open it if a page gives the history.
- **Montague's own wording** (open check 2) still stands. From memory the original reads "…artificial languages of logicians; indeed I consider it possible to comprehend the syntax and semantics of both kinds of languages within a single natural and mathematically precise theory" [U, memory]. If so, Janssen changed more than the two places his italics mark, so open the source before any page quotes it.

Not rechecked: Goedel-Code-Prover, AutoVerus, Xiong and Staab, Xiong 2026, Katsumata, Rival and Dubut beyond the abstract (holds), Riley and Darais (key phrases hold), the Vals harness and Autoform-Hard pages (URL slugs not found; Terminal-Bench 4.1, 71.72%, updated 12/17/2026, holds). Blocked: nothing beyond the note's list; phil.uu.nl/~janssen/ returns 404, so the ozsl copy was used.
