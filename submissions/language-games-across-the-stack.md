# Language games across the stack

Captured 2026-12-19, from the discussion of AI working on compiled binaries (`submissions/ai-binary-modification-research.md`, with its cold check).

Marks: **[A]** Jules's position, verbatim or near-verbatim; **[S]** Claude's observation or suggestion, to be confirmed; **[U]** unverified, to go through a research round before it backs anything.

## 1. The question

- [A] "In order to be able to do these operations on binaries there needs to be enough understanding across the language stack to be able to do that. There are concepts that are rewritten (higher level language compiling) in lower languages. So how do those language games translate?"

- [A] "There has to be understanding of the concept and relations in order to do this, to be able to run a 'solution algorithm' of this kind." (On models editing executables directly.)
- [S] This meets the *Why a cathedral* capture's chain (continuation → algorithm → concepts, `plan/why-a-cathedral/why-a-cathedral-1.md`): success on unseen binary-editing tasks would need a solution algorithm, and an algorithm needs concepts and their relations to work on. The open question is at which level those concepts sit: the binary game's own (bit patterns, instruction effects, data flow), the source level's (loops, types), or both, related by a learned correspondence. Evidence that could tell them apart: interpretability (internal features matching loops or variables), transfer (across architectures, or from source tasks to binary tasks), and success on tasks unlike the training data.

- [A] "With programming languages we can have exact same result implementations across the languages, binary included. So what are the concepts, their relations, how do they translate? What are the concept differences between languages etc.? Is there research of this kind (language games, meaning, knowledge, understanding, etc) happening on programming languages?"
- [A] Proposal: look at programming languages and at what is happening with programming in AI, to further our ideas and understanding, and apply category theory to language tools alongside current development.
- [S] Behaviour is a fixed referent that natural language lacks: implementations in different languages (and the binary) can be exactly equivalent while their concept sets differ (a loop in C, a fold or recursion in Haskell, a jump in assembly). A clean test of the division into language games and vocabulary, with exact translation at the level of behaviour.
- [S] Category-theory lenses, to be checked: a correct compiler as a commuting square (Rattle's backend proofs); abstraction and decompilation as a Galois connection (§ 4); an enriched category of code built from a model's continuation probabilities, comparing the categories from source and from assembly (the climb's "comparing two concrete categories", Vlassopoulos's Morita programme); formal concepts from tables of code tokens against contexts, checked against the semantics. The first two are established theory; the last two as tools for understanding language games are SPLectrum's own idea.

- [A] Scope (2026-12-19): "I want to look at simple systems, e.g. a z80 processor where there are already higher level languages, reduced binary instruction set. We are not interested in dealing with very complex systems (to get results) as would be an aim for the programming community."
- [S] Candidates to weigh against that aim: the Z80 (8-bit, higher-level languages exist, but a large and irregular instruction encoding with prefixes); the 6502 (about 56 instructions, also with BASIC and C compilers); RV32I, the base RISC-V set (about 40 instructions, a formal specification in Sail, C compilers). Which is simplest depends on whether the aim is a small instruction set, a regular encoding, a formal semantics to check against, or a living culture of higher-level languages. To be checked, not decided here.

## 2. The stack as formalised language games

- [S] Each layer is a language game of its own: source (loops, types, ownership, names), intermediate representation (values and data flow), assembly (registers, jumps, calling conventions), machine code (bytes). Each is formalised, so within it a word's use is locked to one flavour (the glossary's wording: settled in practice, formalised into a locked concept flavour), as far as the formalism goes: C leaves overflow undefined, and that is where binary edits and model-written code part from the reference (research note on the stack, § 7).
- [S] That is why a compiler can translate where Benjamin's *Brot* and *pain* cannot be swapped: meaning has been narrowed to behaviour **at a chosen level of observation**, and compilation guarantees only that. The field says so itself: Cousot and Cousot (2002) call a transformation correct when both programs give the same observational abstraction, and choosing it is "part of the problematics"; a compiler is "fully abstract" when it keeps exactly the source's contextual equivalences, which fails when the source "is not strong enough" to encode the target (Devriese and others, 2017, as checked). Intent, names and the reason for a construct are dropped; structure and even an author's style partly survive.
- [S] Sameness of meaning in code is defined by contexts: two phrases are equivalent when no surrounding program can tell them apart (Morris's extensional equivalence, 1968/69; glossed by the field itself with Leibniz's "no test to distinguish them"). Close to the Yoneda idea and to distributional meaning; no source found that links them.

## 3. How a concept crosses the stack

- [S] **Erased as a concept, surviving as behaviour and structure:** ordinary compilation. Control structure survives and is recovered by rule (structuring algorithms); names, comments and custom types do not.
- [S] **Carried down as a contract:** Rattle ("Every fair run of the executable corresponds to a fair run of its MIR", for programs without foreign code), Anthropic's binary-level proofs (22 October 2026), and earlier, invariants translated down with the code (Rival, 2004). It travels as an obligation, not as a word.
- [S] **Recovered from patterns:** decompilation by models; names and types guessed back, with much memorised (DIRE: 85.5% of names on functions seen in training, 35.3% on unseen); outputs that pass every test can still behave differently (5.4% in one 2026 study, 8–33% in another).
- [S] **Worked on in the lower game from a higher request:** general models given the bits of an executable and a one- or two-sentence change request (Chacón Sartori, arXiv 2611.35246, single author): the best model solves 94 of 100 fresh tasks from bits alone; its failures are mostly, in the paper's words, "a detail of the encoding" (reading: a signedness relation), and they persist with hexadecimal input but disappear with the disassembly listing. Not "learned inside the lower game": the models are not trained on binaries, and the request is a higher-level statement of behaviour. The paper does not speak of understanding.
- [S] SuperCoder (2025–26): better within one game (assembly from -O3 assembly) than across games (C to assembly); LLMs "cannot replace compilers themselves", "at least in their current state".
- [A, open] Jules's point (§ 1) is supported as far as competence, transfer and success on fresh tasks go; how concepts are held inside is untested: no interpretability study of models on binaries was found.

## 4. The conjecture, after the round

- [S] Dropped as stated. Compiling and decompiling are not a Galois connection, and nobody states the fixed-point reading. What holds: in abstract interpretation the abstract domain is the set of fixed points of an upper closure operator (Cousot and Cousot 1979, Theorem 5.2.0.2, read from the scan), and Galois connections between source and target are used for compiler correctness (Abate and others, ESOP 2020). These are monotone; formal concept analysis uses the antitone kind. One applied paper uses both together (Ivanović, Carro and Hermenegildo, 2011) without equating them.

## 5. What the field already holds, and what is open

- **Language games for programming exist:** Tomas Petricek, "Against a Universal Definition of 'Type'" (2015), a section "Language games and how we use types", quoting *Philosophical Investigations* § 43; *Cultures of Programming*, § 5.13 "The Meaning of Types Is Their Use"; a concept such as a type "may mean a different thing to each of the cultures" of programming. The nearest counterpart to the vocabulary/language-game split, in his own words.
- **Concept differences between languages, formally:** Felleisen (ESOP 1990; *Science of Computer Programming* 1991): a construct adds expressive power if translating it away needs "a global reorganization of the entire program"; if adding it changes which phrases are equivalent, it cannot be translated away locally (one direction only). Paradigms as concept sets (Van Roy: 27 paradigms); "paradigm" itself from Kuhn via Floyd (1978).
- **Translation, from the start:** the 1954 ACM glossary's "translate", "from one language to another without significantly affecting the meaning"; early writers on translation into "the language the machine can understand", a metaphor that later "lost its anthropomorphic connotation" (Nofre, Priestley and Alberts, 2014). The universal intermediate language UNCOL ended a year after its 1961 proposal.
- **One diagram for code and natural language:** Janssen, "Algebraic translations…" (*Theoretical Computer Science*, 1998): correct translation as a commuting diagram for compilers, database views, machine translation and Montague grammar, with the decoding map running back from target to source meanings; and languages "for which no embedding is possible".
- **Normativity:** Raymond Turner (2010): a compiler "passes the burden of normativity from one language to another"; Kripke's rule-following argument against letting the machine fix meaning.
- **Open, found nowhere:** the Bradley–Terilla construction or formal concepts applied to code token statistics (nearest: CoCoA, arXiv 2510.00476, concepts in a code model's embeddings by clustering, checked against static analysis; Snelting and Lindig's concept analysis on structural tables; Maeda, Torii and Hidaka 2024 on natural language); comparing languages' concept sets over a parallel corpus (Iverson asked for it in 1979); contextual equivalence read beside Yoneda; translation theory (Benjamin, Quine) applied to code.

## 6. Meets

- The vocabulary division (language games as concept sets, a vocabulary spanning many games): the stack as one vocabulary, its layers as games; Petricek's cultures of programming.
- `submissions/the-nowhere-context.md`: the chosen level of observation (Cousot), full abstraction's dependence on what each language can observe, Turner's burden of normativity: each time, a vantage chosen and then treated as what counts.
- `submissions/programming-languages-practice-research.md`, `plan/small-model-experiments/machine-language-experiment.md` (simple systems, § 1), `submissions/new-ideas-need-new-languages.md`.
- The Benjamin post (*Brot* and *pain*): translation that works by narrowing meaning.

## 7. Research notes

- `submissions/language-games-across-the-stack-research.md` (the five questions and Jules's addition), `submissions/programming-languages-meaning-research.md` (meaning, knowledge, understanding, language games in programming), `submissions/ct-programming-languages-and-ai-research.md` (category theory of programming languages; AI programming 2025–2026; seven exercise options), each with its cold check, which overrides the body.
