# Language games across the stack — research note

Research round, 2026-12-19, for the capture `submissions/language-games-across-the-stack.md` (its § 6, five questions) and Jules's addition to its § 1: "There has to be understanding of the concept and relations in order to do this, to be able to run a 'solution algorithm' of this kind", said of models that edit executables directly.

**Marks.**
- **[C]** checked against a source opened in this round. Sources are named by arXiv number (A:number; "abs" = abstract page only, "full" = full text read) or by T-number in the source list. "As quoted in T…" means the wording was read in that secondary source, not in the primary.
- **[U]** unverified. "[U, search]" = a search summary said so, the source was not opened; "[U, memory]" = not even that.
- **Reading:** my own inference from checked material. No source claims it.

**Access.** arXiv (abstract pages, API, full text), di.ens.fr (Cousot, Rival), usenix.org, ndss-symposium.org, plato.stanford.edu, a Technology and Culture PDF on a third-party host, and several author pages opened. iris.univr.it (Dalla Preda, Giacobazzi) and core.ac.uk (Chun) gave HTML instead of the PDF. Cousot and Cousot 1977 and 1979 opened as scanned images with no text layer, so they were not read.

**Disclosure.** This note was written by a Claude model. Claude Opus 5.5 is one of the models in the main study (§ 1). Its figures are quoted from the paper, not judged here.

---

## Headlines

1. **Chacón Sartori (2611.35246)** gives models a small AArch64 executable as bits and a change request of one or two sentences. They answer once, with byte edits. Hidden tests decide. Claude Opus 5.5 solves 94 of 100 tasks with no source and no listing; most other models need a disassembler listing, an assembler, or both. The paper never says the models "understand". Its own terms are steps (reading, decoding, specifying, writing) and bottlenecks, and it says outright that its outcome labels "do not say what the model intended" (§ 1).
2. **The capture's § 4 conjecture is misframed.** A Galois connection does give closure operators, and their fixed points are exactly what an abstraction can express. But compile and decompile do not form a Galois connection. The nearest stated framework is Cousot and Cousot (2002). In it, programs are abstractions of their semantics, the map from semantics back to program is called "decompilation", and a transformation is correct when both programs give the same *observational abstraction*. On that reading, what survives compiling is behaviour at a chosen level of observation, not concepts as fixed points. No source found links abstract interpretation to formal concept analysis (§ 2).
3. **"Compilation is translation" is the field's founding metaphor, not a later analogy.** The ACM glossary of 1954 defined a compiling routine as one that "translates a program expressed in pseudo-code into machine code", and *translate* as changing information "from one language to another without significantly affecting the meaning" (as quoted in Nofre, Priestley and Alberts 2014). Neural decompilation papers still pose the task as translation. No one was found using Wittgenstein's language games, or translation theory (Benjamin, Quine), for compilation (§ 3).
4. **No interpretability study of what language models hold inside when they read assembly or binaries was found.** The evidence is behavioural: transfer across architectures, gains from training on aligned source–IR pairs, and cases where a model states types and intent that work across architectures. Counter-evidence: simple features match deep models on binary similarity, and models can be fooled by adversarial edits (§ 4).
5. **Recovery runs at two levels.** Structure (loops, conditionals) is recovered by rule, and classical methods still dominate it. Names and custom types are, in DIRTY's words, "technically impossible to recover" by rule, and are predicted statistically: names 66.4% and types 75.8% (DIRTY). The figures lean on memory: DIRE matches 85.5% of names for functions whose body appears in training and 35.3% for those whose body does not (§ 5).
6. **On Jules's addition**, the sources support something narrower than "understanding of the concept and relations", and leave the stronger claim open. They show competence that follows stated rules on fresh formats, carries over across architectures and file sizes, and often finds edits other than the compiler's. They do not show what is represented inside. The paper with the strongest result declines to say. The failures of the best model sit on a relation the request implies but never names (signed or unsigned comparison) (§ 6).

---

## 1. Chacón Sartori, "Do Language Models Still Need the Compiler? Direct Editing of Executables and the Decoding Bottleneck"

arXiv 2611.35246, cs.SE; v1 25 November, v2 12 December 2026; single author, Camilo Chacón Sartori, Apeiron Intelligence, Spain; no venue stated [C, A:2611.35246 abs and v2 full]. Data and code on Zenodo, doi 10.5281/zenodo.25137974 [C, full]. The author states he used Claude "to write the code that runs and analyses the experiments and draws the figures, and to polish the prose" [C, full, declaration].

**The question.** "can a language model change a compiled program by editing its bytes, with no compiler in the loop?" The paper calls this "direct editing" [C, full § 1].

**What is edited.** 100 tasks in 20 families of 5. Each task has two C programs of 10 to 15 lines, the original and the modified one, built for AArch64 Linux with GCC 12.2 (-O1, static, no C library, functions aligned to 64 bytes) and stripped of symbol names. The executables are 1,480 to 1,592 bytes [C, full § 3.1–3.2]. There are three kinds of change: a value change (30 tasks), a decision change (35) and inserted logic (35). Each change touches one line of source; the reference edit changes 1 to 49 bytes and never the file length. For 15 tasks only data bytes change; for 85 instruction bytes change too [C, full § 3.1, § 3.9].

**How tasks are specified.** One user message, no system message, no tools. It holds a short description of the format, the change request "in one or two sentences", one of five levels of source information (A none; B header files; C an older source file; D the exact source; E the change as a diff), optionally the `objdump` listing, the executable written as bits (8 binary digits per byte), and the answer format [C, full § 3.3]. The answer is a list of search-and-replace edits on the bits; each old run must occur exactly once and keep its length [C, full § 3.4]. One attempt, no feedback, an output limit of 60,000 tokens [C, full § 3.6].

**How it is checked.** 5 to 8 hidden tests per task (6.2 on average), covering new and old behaviour. Expected values come from running the compiled modified source. "No model takes part in the scoring." [C, full § 3.5]. Failed runs are sorted into wrong place (locating), wrong change (writing) and broke the rest (preserving). Because tests are few, every solved run was also run on 162 to 544 further inputs [C, full § 3.5, § 4].

**Results** [C, full § 4, Table 3, Table 5].
- Runs solved out of 500, bits only and with listing: Claude Opus 5.5 491 and 498; DeepSeek-V4.1-Flash 238 and 490; gpt-oss-120b 89 and 190; MiniMax-M3 47 and 142; Qwen3-235B 69 and 112; Nemotron-3 Super 25 and 90.
- With the source file and the compiler (the usual route, level D), five models solve 95 to 100 of 100.
- Controls take single steps away. Hexadecimal input lifts DeepSeek from 89 to 186 of 200; an assembler writing the bytes lifts gpt-oss from 39 to 74, MiniMax from 25 to 80, Nemotron from 12 to 36 of 100.
- Of 2,481 solved runs, 2,478 agree with the compiled modified program on every further input "for which the source program is defined". 70 more differ where C leaves overflow undefined, and so do 15 of the 493 source files the models wrote for the compiler.
- Solved edits are often not the compiler's edit. Opus 5.5 changes fewer bytes than the compiler in 207 of 416 solved instruction runs with bits only (209 of 423 with the listing); part of this is unwind data the compiler also rewrites, and in the rest "the instructions themselves are fewer". The weaker models sometimes reach the new behaviour "through the data", for example by swapping two printed texts instead of negating a test.
- Opus 5.5's 11 failures: 10 change the right region and miss by one bit. Eight are in one family that asks for a lower bound; the edit keeps the signed comparison (`gt`) where the range test needs the unsigned one (`hi`). Repeated calls: 17 of 60 solved, all 43 failures keep the signed condition.
- Beyond the small files, with tools to read the file: on 541-kilobyte executables Opus 5.5 solves 90 (bits) and 99 (disassembler) of 100; on x86-64, 92 and 94. On 17 real Toybox commits, 20 of 34 runs with bits only and 21 of 34 with the disassembler. None of the solved patches breaks a test of another command.

**What the author says, and declines to say.**
- The word "understand" occurs only in titles of cited works [C, grep of v2 full text]. The paper's account is four steps: "reading the digits, decoding the instructions, specifying the change and writing its bytes"; "Specifying the change is inferred from what stays unsolved once tools take the other steps. Under this reading, Claude Opus 5.5 takes all four steps on these executables" [C, full § 4.5].
- On the outcome labels: "they do not say what the model intended" [C, full § 4.3].
- The results are "consistent with two bottlenecks"; the pipeline advice is "two measured elements and three hypotheses" [C, full § 5.1, § 6].

**Limits the author states** [C, full § 3.9, § 5.2–5.4]. "We do not claim that the tasks are representative of real fixes." The executables are small by design, and the real-program tasks "are few". In two families the change request quotes text stored as written, so the bytes "can be found by searching for the text". In 34 of 35 insert-logic tasks the new code goes into the alignment padding. Only one run per task, one provider per model, default sampling. The three pipeline hypotheses were drawn from all 100 tasks, none held out. Opus 5.5 nearly saturates the set, so "a harder evaluation needs tasks beyond it".

**Leakage and memorisation, as the paper handles them** [C, full § 3.9, § 4.6]. "The tasks were generated for this study and were not published before the runs; the C idioms they use are common." Tests are hidden. On Toybox, two of the 17 commits postdate the model's stated knowledge cutoff (June 2026); Opus 5.5 solves 4 of 8 runs on those two, against 37 of 60 on the other 15.
- Reading: generated tasks with hidden tests rule out recall of the task itself. They do not rule out general knowledge of AArch64 encodings and of common GCC output, which is public. That knowledge is what the task needs, so it does not count as leakage. Five variants per family make the 100 tasks about 20 kinds of change. The Toybox commits before the cutoff are public and could be in training; two later commits are too few to decide.

**Related, opened at abstract level.**
- Yi and Song, "Beyond Source Code: Can Language Models Program Raw Representations?" (RepresentationBench, 6 December 2026). Ten families of raw representations, "a freshly sampled format" per item; "freshly randomized formats are as easy as familiar ones, and answers on identical bytes change exactly when the rules do", but "executables run but compute the wrong function"; "Following a specification and building an exact artifact are separate abilities" [C, A:2612.10079 abs].
- Xenos and Giannopoulos, "Programming in the Machine Code Space" (blog, November 2026). One model reads hex dumps with no tools, explains five binaries, edits three and writes three. Their own framing: "LLMs can now understand and write machine code." [C, T10]. It is a blog, with one attempt per program.

**What the capture gains or loses.** § 3's "learned inside the lower game" needs rewording: see § 7.

---

## 2. Abstract interpretation, Galois connections, formal concept analysis

**What a Galois connection gives in abstract interpretation** [C, T2, the passage on closure operators, its formula (8)]. α (abstraction) and γ (concretization) between a concrete and an abstract ordered set, with α(x) ≤ y if and only if x ≤ γ(y). "An immediate consequence is that a Galois connection defines closure operators": α∘γ is a lower closure (monotone, reductive, idempotent) and γ∘α an upper closure (monotone, extensive, idempotent). Idempotence "can be interpreted as the fact that all information is lost at once in the abstract interpretation process"; "one can reason upon the abstract interpretation using only" the concrete domain and the image of γ∘α. The concrete elements that γ∘α leaves unchanged (its fixed points) are exactly the properties the abstract domain can state without loss. Reading: that is the formal content of "fixed points of the round trip".

**What a Galois connection gives in formal concept analysis.** FCA "is built on a special type of Galois connections called polarities" [C, A:1309.5134 abs]. Its maps reverse order, while abstract interpretation's preserve it; "a Galois connection with order-preserving maps is also called an adjunction" [C, A:1309.5134 full § 1]. Birkhoff's bijection: every relation between two sets gives a polarity, and conversely [C, same]. The closed sets of the double derivation are the concepts [U, memory; the site's enriched-category page states the same for the nucleus].
- Reading: the mathematics is shared (closure operators, fixed points, lattices), and the roles differ. In abstract interpretation the connection approximates one semantics by a coarser description of the same thing, and soundness runs one way. In FCA it pairs two different kinds of thing (objects and attributes), and neither side approximates the other.

**Has anyone tied the two?** Not found, after several targeted searches [U, search: no result]. Near misses:
- Denniston, Melton and Rodabaugh's FCA paper appeared in a Festschrift for David Schmidt, an abstract-interpretation researcher [C, A:1309.5134 comment]. The paper itself is about polarities, not program analysis.
- Concept analysis was applied to legacy source code for modularisation in the late 1990s (Snelting, Lindig; Siff and Reps) [U, memory]. That is FCA on a table of program parts and their features, not abstract interpretation, and not decompilation.
- Pattern structures and their projections (Ganter and Kuznetsov, 2001) approximate descriptions much as abstract domains do [U, search]. No link to abstract interpretation is stated.

**Abstract interpretation and decompilation: what is stated.**
- **Cousot and Cousot, POPL 2002** [C, T1]. "Programs can be considered as an abstraction of their semantics. For example the syntax of programs records the existence of variables and maybe their type but not the sequence of their successive values during execution". The paper sets a Galois connection between the semantic domain and programs taken "up to a syntactic equivalence", where two programs are equivalent when their semantics are equal; p[S] is "the simplest program whose semantics upper-approximates S". "The transformed program tP can be viewed as the decompilation p[t[SP]] of its semantics t[SP]." Correctness: "A transformation is correct iff, at some level of abstraction, the observation of the execution of the subject program is equivalent to the observation of the execution of the transformed program"; "The specification of the observational abstraction αO should be considered part of the problematics." The introduction lists compilation and reverse engineering among program transformations.
  - Word test: "decompilation" here means going from a semantics back to program text, not from a binary to source.
  - Reading: on programs taken up to semantic equivalence, the round trip from program to semantics and back changes nothing by construction. Names and the reason for a construct are already gone in the quotient. What a correct compile preserves is αO, the chosen observation. This backs capture § 2 ("compilation guarantees only that behaviour is preserved"), with a qualifier: behaviour *at a level of observation someone chose*.
- **Rival, "Certification of Compiled Assembly Code by Invariant Translation"** (STTT 2004) [C, T4]. Analyse the source, translate the invariant to the assembly, check it there. On what compiling loses: "a loss of structure at compile time … the control structure of assembly programs is based on gotos … the data structures (like arrays, records or enums) are translated into more complicated assembly structures since everything turns into a sequence of memory cells". The key for the translation is "the debugging information provided by the compiler, which describes the correspondence between source and target variables and program points". Reading: a precedent for the capture's "carried down as a contract". The concept goes down as an invariant, with a dictionary.
- **Kinder, Zuleger and Veith** (VMCAI 2009) [C, T5]: an abstract-interpretation framework that recovers the control-flow graph of a binary, offered because "a generic strategy without assumptions on compiler idioms or debug information is lacking"; it gives "the most precise overapproximation of the control flow graph with respect to the used abstract domain". This is the closest stated tie between abstract interpretation and recovering structure from binaries. It recovers control flow, not concepts.
- **Dalla Preda and Giacobazzi** (ICALP 2005; Journal of Computer Security 2009): attackers who read code are modelled as abstract domains, and an obfuscation's potency is measured in "the lattice of abstract interpretations" [U, search; PDFs blocked]. If confirmed, this is the nearest existing formal account of "what a reader of the binary can understand": the properties an abstract domain can observe.

**Verdict on the § 4 conjecture.** The conjecture is unsupported, and its round-trip form is misframed.
- Compile and decompile are not a Galois connection. Compilation is a many-to-one map between two languages, and decompilation (by rule or by model) is neither unique nor adjoint to it. Reading.
- Where the formalism does apply (Cousot 2002), the fixed points of program → semantics → program are trivial, because programs are already taken up to their semantics. The non-trivial fixed points lie on the semantic side: the behaviours some program expresses exactly.
- A narrower form survives as an idea nobody has stated: take a table of programs (or binaries) against observable properties, form its concept lattice, and ask which concepts the compile step preserves. On Cousot's account, these would be the concepts whose properties fall inside αO. Reading only.
- The empirical round trip exists, but at the low end. Meta's LLM Compiler lifts assembly to IR and compiles it back: "if the assembly is identical then the IR is correct", a "lower bound on correctness"; 45% round trip, 14% exact match [C, A:2407.02524 full § on disassembly, and abs]. This tests the lift, not concepts.
- Not only behaviour survives compilation: coding style does. Caliskan and others attribute stripped, optimised binaries to their programmers with "accuracy of up to 96% with 100 and 83% with 600 candidate programmers" [C, A:1512.08546 abs]. Reading: what survives is more than αO, so "only behaviour survives" is a guarantee, not a description.

---

## 3. Compilation and decompilation as translation

**History: translation is where the vocabulary started.** Nofre, Priestley and Alberts, "When Technology Became Language: The Origins of the Linguistic Conception of Computer Programming, 1950–1960" (*Technology and Culture* 55(1), 2014, 40–75) [C, T3]:
- "By the early 1950s, translation had become a central metaphor used to make sense of the activity of programming". The ACM *First Glossary of Programming Terminology* (1954) defined a compiling routine as one that "translates a program expressed in pseudo-code into machine code", and *translate* as "to change information (e.g. problem statements in pseudo-code, data, or coding) from one language to another without significantly affecting the meaning" [C, as quoted in T3, p. 47 and n. 27].
- Margaret Harper (Remington Rand, 1954): "If Russian can be translated into English . . . why not one computer code into another?" Allen Newell (RAND, 1955): through the study of machine translation "[w]e might be a lot closer to 'real' automatic programming of computers." [C, as quoted in T3, p. 48].
- Robert Bemer (IBM, late 1950s; T3 gives the context, not a year in the text read): "existing algebraic languages are all mappable into one another by pre-processors." [C, as quoted in T3, p. 57].
- UNCOL (SHARE, 1958): an intermediate language "that abstracted from the idiosyncrasies of specific machines", with one translator per machine and one generator per problem-oriented language [C, T3, p. 60]. Reading: a pivot language, which is the role compiler IRs play today. IRCoder calls IR "shared across programming languages" [C, A:2403.03894 abs].
- The authors' thesis: the metaphor moved from anthropomorphic communication with a machine to formal language in the sense of logic and linguistics. ALGOL 60's syntax and semantics were set out "in a manner reminiscent of Rudolf Carnap's model of a formal language" [C, T3, pp. 41, 65]. They leave aside "the suitability of the use of the language metaphor" [C, T3, n. 1].
- The DSL history page's "Formula Translation" for FORTRAN matches T3 (IBM's "Mathematical FORmula TRANslating System") [C, T3 n. 28].

**Philosophy of computing.** The *Stanford Encyclopedia* entry "The Philosophy of Computer Science" (Angius, Primiero, Turner) uses the word in passing: high-level instructions "are compiled, i.e., translated, by a compiler into assembly code"; source code "can be compiled in a multiplicity of machine languages" [C, T9 § 1.2]. Its levels-of-abstraction scheme is already in `submissions/programming-languages-practice-research.md`. Nothing found treats compilation through translation theory (equivalence, foreignisation, untranslatability) or through Wittgenstein's language games [U, search: no result]. Wendy Chun's "On 'Sourcery,' or Code as Fetish" (*Configurations* 16(3), 2008) argues that source code becomes source only after execution [U, search; text blocked].

**Compiler textbooks.** The Dragon Book's opening definition (a compiler reads a program in a source language "and translate[s] it into an equivalent program" in a target language) circulates in lecture notes; the book was not opened [U, search].

**Decompilation as translation, in the field's own words.**
- Katz, Olshaker, Goldberg and Yahav, "Towards Neural Decompilation" (2019): "Given a compiler from a source language S to a target language T, our approach automatically trains a decompiler that can translate (decompile) T back to S." [C, A:1905.08325 abs].
- Liang and others (SEAM, 2021): rule-based decompilers "only functionally restore" code and "are still powerless to recover semantic information"; their aim is to "translate low-level PL into accurate and user-friendly high-level PL" [C, A:2112.15491 abs].
- Meta's LLM Compiler: disassembly as "the inverse translation of clang" [C, A:2407.02524 full].
- The 2026 survey of 405 decompilation studies: machine learning "has been taken up where a recovered artifact can be posed as a prediction, translation, or refinement problem" [C, A:2611.21612 abs].
- Schwartz and others (Phoenix, 2013) use another word: "decompilation, the study of recovering abstractions from compiled code" [C, T6 abstract].

Reading: two vocabularies coexist. "Translation" (the 1950s glossary; neural decompilation) assumes an equivalent text exists on the other side. "Recovering abstractions" and "lossy" (Phoenix, DIRTY, Idioms) assume something was dropped and must be supplied again. The capture's *Brot*/*pain* contrast sits closer to the second.

---

## 4. What models represent when they work on assembly or binaries

**Interpretability.** No probing, sparse-autoencoder or circuit study of a language model's internals on assembly, IR or binaries was found (arXiv API queries, several phrasings) [U, search: no result]. Probing studies exist for source-code models (syntax trees, data and control flow) [U, search]. One source-level result, that models trained on programs develop representations of program semantics (Jin and Rinard), is in the programming-languages note [U, not re-opened here]. "Not found" is not "does not exist".

**Learned source–assembly correspondences.**
- LLM Compiler (Meta, 2024): Code Llama further trained on "546 billion tokens of LLVM-IR and assembly code", fine-tuned to emulate the compiler and to disassemble [C, A:2407.02524 abs]. The paper speaks of "understanding" in a loose sense ("enhances the understanding of compiler intermediate representations"); it offers no interpretability evidence [C, full, grep].
- IRCoder (2024): continued training on about 4 million source files paired with their IR, "forcing the Code-LMs to (1) learn the IR language and (2) align the IR constructs with respective constructs of various programming languages", gives "sizeable and consistent gains" across languages and tasks [C, A:2403.03894 abs]. Behavioural evidence that a learned correspondence transfers.
- Instruction alignment (ASE 2026): models fine-tuned for function similarity "exhibit substantially better instruction alignment than their pre-trained model", alignment taken from compiler debug information; adding it as a training objective helps further [C, A:2608.11766 abs].
- "C-ing Clearly" (2025): training data built with the matching C code improves summarising and vulnerability detection on assembly [C, A:2512.14500 abs].

**Higher-level concepts when reading binaries.**
- For: Trex (2020) learns "execution semantics" from short execution traces and transfers to function matching across architectures, optimisations and obfuscation [C, A:2012.08680 abs]. Gagnon and others (2025–26) have a model write out "input/output types, side effects, notable constants, and algorithmic intent" from assembly, which reach 42% and 62% recall@1 across architectures and optimisation levels with no training for the matching [C, A:2509.23449 abs]. Shang and others: LLMs "can understand binary code to a certain extent" (function-name recovery and summarisation) [C, A:2404.09836 abs, A:2504.21803 abs]. Word test: "binary code understanding" is a task family in this field, not a claim about inner states.
- Against, or caution: "a simple interpretable model with a few basic features can achieve a comparable result to that of recent deep learning-based approaches" on binary similarity [C, A:2011.10749 abs]. Deep binary-similarity models are "susceptible to both targeted and untargeted attacks" [C, A:2303.11143 abs]. Nova: LLMs "do not directly generalize to assembly code" because of its "low information density" and "diverse optimizations" [C, A:2311.13721 abs]. A byte-native model for malware: "off-the-shelf models lack both accuracy and insight" [C, A:2606.02834 abs].

---

## 5. Idiom recovery in decompilation

**By rule: structure.**
- Control-flow structuring recovers loops and conditionals from the control-flow graph by pattern matching ("structural analysis"); where no pattern matches, decompilers emit `goto` [C, T7 abstract].
- Phoenix (Schwartz, Lee, Woo, Brumley; USENIX Security 2013): a semantics-preserving structuring algorithm; on 107 GNU coreutils programs it "outperforms the de facto industry standard decompiler Hex-Rays in correctness by 114%, and recovers 30× more control-flow structure than existing structuring algorithms" [C, T6]. Variables and types come from a separate step, TIE [C, T6 § on variable and type recovery].
- DREAM (Yakdan and others; NDSS 2015): "pattern-independent control-flow structuring", "the first decompiler to offer a goto-free output"; more compact code than Hex-Rays for 72.7% of functions [C, T7].
- Types by rule: Retypd (PLDI 2016). Source-level types "are erased very early"; "type information in a stripped binary is essentially nonexistent"; a type system with recursive types, polymorphism and subtyping, built from "a catalog of challenging cases"; pointer `const` recovered "with 98% recall" [C, A:1603.05495 abs].
- The 2026 survey: "Classical techniques still dominate front-end recovery, IR lifting, and control-flow structuring (277 of 394 primary studies are classical)"; "ML has not displaced the classical pipeline" [C, A:2611.21612 abs].

**Statistically: names and types.**
- DIRTY (USENIX Security 2022): "Decompilers are able to deterministically reconstruct structural properties of code, but comments, variable names, and custom variable types are technically impossible to recover"; it recovers "the original names written by developers 66.4% of the time and the original types 75.8% of the time" [C, A:2108.06363 abs].
- DIRE (ASE 2019): exact original names "up to 74.3% of the time" [C, A:1909.09029 abs]. The follow-up splits the test set. 85.5% on functions whose body appears in training, 35.3% on those whose body does not, with 77.6% of the test set in the first group [C, T8 § 4]. Reading: much of the headline figure is recall of seen code. The unseen-code figure is the one that speaks to generalisation.
- Idioms (2025): neural decompilation that also writes the user-defined types; "because compilation is lossy, deterministic decompilers produce code that is missing many of the details … Neural decompilers … statistically fill in these details"; 54.4% on ExeBench against 46.3% for LLM4Decompile [C, A:2502.04536 abs].
- Checking neural output: Faultless (2026) compares a neural decompiler's output with a deterministic decompiler's, by symbolic execution, because neural decompilers "can also make mistakes, producing code that is not equivalent to the original" [C, A:2609.34089 abs]. The behavioural-divergence figures (5.4% average, 8–33%) are in the earlier note's cold check.

Reading: the split matches the capture's two routes. Structure is carried by the binary's control flow and is read back by rule. Names and types are not carried and are supplied from what similar code usually looks like.

---

## 6. Jules's addition: understanding of concepts and relations

The claim: to edit executables directly, "there has to be understanding of the concept and relations". Both sides, by level.

**Evidence that the success is not shallow.**
- The tasks were new, the tests hidden, and the scoring had no model in it. Solved edits behave like the reference on hundreds of further inputs (2,478 of 2,481) [C, A:2611.35246 full § 4].
- The edits are often the model's own. About half of Opus 5.5's solved instruction edits differ from the compiler's, sometimes with fewer instructions, for example by jumping to code "already in the program" [C, full Fig. 9c, Fig. 10].
- The competence carries across: files 350 times larger, a variable-length architecture (x86-64), and a real program with real commits [C, full § 4.6].
- Rules followed, not formats recalled: on freshly randomised formats, "answers on identical bytes change exactly when the rules do" [C, A:2612.10079 abs].
- Transfer from source-level training and from aligned pairs (IRCoder, instruction alignment, C-ing Clearly) and execution semantics across architectures (Trex) (§ 4).

**Evidence for caution.**
- The authors with the strongest result decline the word. They describe steps and bottlenecks, and they say their outcome labels do not say what the model intended (§ 1).
- Weaker models reach behaviour by routes that skip the instruction: editing printed text (§ 1). Two families can be solved by text search [C, full § 5.4].
- Memorisation is large where it has been measured: DIRE 85.5% on seen bodies, 35.3% on unseen ones (§ 5).
- Simple features match deep models on binary similarity, and models can be fooled by adversarial edits (§ 4).
- Building an exact artefact is a separate ability: executables "run but compute the wrong function" [C, A:2612.10079 abs].
- No interpretability evidence exists either way (§ 4).

**At which level.**
- The binary game's own level (encodings, instruction effects, data flow): this is where the direct-editing evidence lies. The failures of the best model are on this level and are about a relation. The request implies a range test, the instruction encodes signed or unsigned in one bit, and the model keeps the signed one [C, full § 4.4]. The author proposes harder tasks of exactly this kind: "a property that the request implies without naming it and that the instruction encodes in one or two bits" [C, full § 5.2]. Reading: the errors show the model working with the instruction's effect (a comparison) and missing one relation it carries (signedness). That is evidence of structure at this level, short of proving it.
- The source level (loops, types, names): evidence comes from decompilation and from models stating types and intent (§ 4, § 5). Names lean heavily on recall.
- A correspondence between levels: training on aligned pairs helps (§ 4), but no study shows the correspondence inside a model.
- Reading: "understanding of the concept and relations" fits the behavioural evidence as a description of *what is done*: the edits respect the relations the change request implies, mostly. The sources do not settle *how it is held*. Calling it understanding is Jules's position ([A]); the field's own words are "takes all four steps" (Chacón Sartori) and "binary code understanding" as a task name (Shang).

---

## 7. What changes in the capture

- **§ 2, first [S] (each layer a formalised game, use locked): hold, reworded.** Formalisation is a matter of degree. C leaves overflow undefined, and that is exactly where 70 of the solved binary edits and 15 model-written source files part from the reference [C, A:2611.35246 full § 4]. Cousot also treats program text as an abstraction of its semantics, not as the meaning itself [C, T1].
- **§ 2, second [S] (meaning narrowed to behaviour; intent and names dropped): hold, with two qualifiers.** Cousot 2002 gives the formal version: correctness is equality "at some level of observation", and the level is chosen. Not everything else is dropped: style survives compilation (Caliskan), and debug information can carry the correspondence (Rival). The Benjamin contrast stays the capture's own reading; no source makes it.
- **§ 3 "Erased, surviving as behaviour": reword.** Split by kind. Control structure survives as control flow and is recovered by rule (Phoenix, DREAM). Names, comments and custom types are gone and return only statistically (DIRTY: "technically impossible to recover").
- **§ 3 "Carried down as a contract": hold.** Add Rival's invariant translation (2004) as an older, non-AI case: an invariant carried from source to assembly by way of debug information.
- **§ 3 "Recovered from patterns": hold, with the memorisation figure** (DIRE 85.5% seen, 35.3% unseen). The likeness to the Bradley–Terilla line stays a reading.
- **§ 3 "Learned inside the lower game": reword.** "Learned inside" is wrong: these are general models given bits at inference, not models trained in the binary game. "No higher layer to translate from" is too strong: the change request is a natural-language statement of behaviour, and the tasks were compiled from C. Suggested: "Worked in the lower game: edits made on the bits, specified by a sentence about behaviour and checked by hidden tests." The open question stays open; the paper declines to say what the model holds.
- **§ 3 SuperCoder: hold,** with the hedge "at least in their current state" kept (as the capture already has it).
- **§ 4 conjecture: drop as stated.** Replace with the narrower form from § 2 above, if kept at all: concepts over a programs × observable-properties table, and which of them the compile step's observational abstraction preserves. Mark it unsupported, stated by no one.
- **§ 5 Meets: add** `submissions/the-nowhere-context.md` ↔ Cousot's αO, "part of the problematics": the observation level is chosen, not given.

## Open checks

1. Dalla Preda and Giacobazzi on attackers as abstract domains (ICALP 2005; JCS 17(6), 2009): open the paper; the univr.it PDFs were blocked.
2. Cousot and Cousot 1979 (POPL, "Systematic design of program analysis frameworks"), where the Galois connection and closure equivalence are first set out: only a scan was reachable. The 1992 paper (T2) carries the statements used here.
3. The Dragon Book's own definition of a compiler, if a page quotes it.
4. Chun, "On 'Sourcery'" (2008), if the media-studies angle is wanted.
5. Any FCA-and-abstract-interpretation paper: one more try through dblp or Google Scholar, which were not queried.
6. The Chacón Sartori supplementary material (Tables S2–S13) was not read; the Zenodo artefact was not opened.
7. Gastaldi's HaPoC circle: no paper on compilation as translation found under his name; De Mol's and Bullynck's papers on the history of "compiler" and "program" were not searched for directly.

## Sources opened

- A:2611.35246 (v2 HTML, full text, with reference list).
- T1 Patrick and Radhia Cousot, "Systematic Design of Program Transformation Frameworks by Abstract Interpretation", POPL 2002, author PDF at di.ens.fr.
- T2 Patrick and Radhia Cousot, "Abstract Interpretation and Application to Logic Programs", author PDF at di.ens.fr (the Galois connection and closure passage). Venue details as in the author's list [U, memory: *Journal of Logic Programming* 13, 1992].
- T3 David Nofre, Mark Priestley and Gerard Alberts, "When Technology Became Language", *Technology and Culture* 55(1), 2014, 40–75, publisher PDF as hosted on a third-party S3 bucket.
- T4 Xavier Rival, "Certification of Compiled Assembly Code by Invariant Translation", STTT 2004, author PDF at di.ens.fr.
- T5 Johannes Kinder, Florian Zuleger and Helmut Veith, "An Abstract Interpretation-Based Framework for Control Flow Reconstruction from Binaries", VMCAI 2009, author PDF.
- T6 Edward J. Schwartz and others, "Native x86 Decompilation Using Semantics-Preserving Structural Analysis and Iterative Control-Flow Structuring", USENIX Security 2013, usenix.org PDF.
- T7 Khaled Yakdan and others, "No More Gotos", NDSS 2015, ndss-symposium.org PDF.
- T8 Luke Dramko and others, "DIRE and its Data: Neural Decompiled Variable Renamings with Respect to Software Class", TOSEM, author PDF.
- T9 *Stanford Encyclopedia of Philosophy*, "The Philosophy of Computer Science" (Angius, Primiero, Turner), current version.
- T10 George Xenos and Sotiris Giannopoulos, "Programming in the Machine Code Space", sgiannopoulos.github.io, November 2026.
- arXiv abstracts: 1309.5134 (and full text), 1512.08546, 1603.05495, 1905.08325, 1909.09029, 2011.10749, 2012.08680, 2108.06363, 2112.15491, 2303.11143, 2311.13721, 2403.03894, 2404.09836, 2407.02524 (and full text), 2502.04536, 2504.21803, 2509.23449, 2512.14500, 2606.02834, 2608.11766, 2609.34089, 2611.21612, 2612.10079, 2102.11924.

## Blocked or not opened

- iris.univr.it (Dalla Preda, Giacobazzi): HTML instead of PDF. core.ac.uk (Chun): HTML instead of PDF.
- di.ens.fr Cousot 1977 and 1979: scans with no text layer, not read.
- The Dragon Book; Ganter and Wille's *Formal Concept Analysis*; Snelting, Lindig, Siff and Reps: not opened.

## Placement options (options, not decisions)

1. **The Language section** (`docs/language/types/software/`, or `formal/`). One passage, as headline: compilation was named as translation from the start (the 1954 ACM glossary, formula translation, UNCOL as a pivot language), and the field later spoke of decompilation as "recovering abstractions". Backed by T3 and the decompilation sources. The DSL history page's FORTRAN line is already consistent with T3.
2. **The vocabulary strand** (glossary *Bottom line*, *Language game*; `what-is-a-vocabulary`). The stack as a vocabulary and its layers as games stays SPLectrum's reading. Material it can rest on: UNCOL and IR as a shared intermediate; Cousot's "programs as abstractions of their semantics"; the two recovery routes (by rule for structure, statistically for names). The glossary's "formalised, locked to one concept flavour" may want "as far as the formalism goes" (undefined behaviour).
3. **The machine-language experiment** (`plan/small-model-experiments/machine-language-experiment.md`). Chacón Sartori's design is directly reusable: bits against listing against assembler, failures attributed to a step, hidden tests, extra inputs beyond the tests. Two leakage controls worth borrowing: freshly randomised formats (RepresentationBench) and the seen/unseen split (DIRE and its Data).
4. **`submissions/the-nowhere-context.md`.** Cousot's observational abstraction is a formal case of a context promoted to "what counts", with its choice stated as "part of the problematics".
5. **The enriched-category-theory page: no change.** The FCA/abstract-interpretation link is not stated by anyone found; nothing to report there.
6. **Person pages: none proposed.** The Cousots, Rival and the decompilation authors are principals of technical fields no site page leans on yet. Name check: no Cousot, Rival (as a person), Kinder, Nofre, Priestley, Alberts, Chun or Giacobazzi on the site; "Schwartz" on the Grothendieck page is Laurent Schwartz.

## Discard list

- Per-model and per-family counts beyond the headline ones in § 1 (Tables 4–5, the McNemar and Cochran tests, the output-token curves).
- The pipeline hypotheses of Chacón Sartori § 5.1 (byte-order check, output limit): engineering detail.
- Benchmark figures for Nova, SEAM, LLM4Decompile beyond one line each.
- Pattern structures and o-projections (Ganter, Kuznetsov, Buzmakov): no tie to abstract interpretation stated.
- The Xenos and Giannopoulos malware and bug-finding anecdotes: a blog, single runs.
- The Byte Model's malware-classification figures.

## Cold check (2026-12-19)

A second researcher re-opened the priority sources: A:2611.35246 v2 (HTML full text), T1, T2, T3 (the University of Amsterdam repository copy of the publisher PDF), T8 (edmcman.github.io copy), Caliskan's full text, and the arXiv abstracts of §§ 1–5. The checker is also a Claude Opus 5.5 model; the note's disclosure applies here too. Most [C] facts and quotes hold as found. These corrections apply over the note:

**Chacón Sartori (A:2611.35246 v2).**
- **Holds:** the set-up (GCC 12.2.0, -O1, static, stripped; 1,480 to 1,592 bytes; 30/35/35 tasks; 1 to 49 bytes; 15 data and 85 instruction tasks; 5 to 8 tests, 6.2 on average; "No model takes part in the scoring."; 162 to 544 further inputs), Table 3 (all six rows), level A 94 of 100, the controls (DeepSeek 89 to 186 of 200 with hexadecimal; assembler 39 to 74, 25 to 80, 12 to 36), 2,478 of 2,481, the 70 and the 15 of 493, Toybox 20 and 21 of 34, the cutoff split (4 of 8 against 37 of 60), "they do not say what the model intended" (§ 4.3), the four steps and "Under this reading" (§ 4.5), "two measured elements and three hypotheses", "a harder evaluation needs tasks beyond it", the limits quoted, the AI declaration.
- **Output limit:** 60,000 tokens except Nemotron-3 Super, 32,768, its provider's limit (Table 3 caption).
- **"Understand":** not only in cited titles. It occurs once in the related-work prose, as a task name ("Shang et al. [11] evaluate models on binary code understanding", § 2). The point stands: the paper never applies the word to its own models.
- **§ 6, the example belongs to another model.** Fig. 9c (the edit that drops the frame-pointer instruction and jumps to code "already in the program") is a DeepSeek-V4.1-Flash run, not Opus 5.5. For Opus 5.5 with bits only: 207 of 416 solved instruction runs change fewer bytes than the compiler, 69 of them only by leaving the unwind data as it was, and 33 more change other bytes, as many or more (Fig. 10, § 4.2). Its instructions differ from the compiler's in about 171 of 416 runs (my arithmetic). "About half differ" should read "about two in five differ in their instructions".
- **"The failures of the best model" (headline 6, § 6) are 8 of 11.** Eight are the signed/unsigned case in family I5. Two are a register field (x0 for x1, task D5_02, with the listing), and one is a miscounted run of nops. The paper's own summary: "What fails is a detail of the encoding: the sign of a comparison, one register field among several, or the length of a repeated run" (§ 4.4). "About a relation" is the note's reading; mark it so. The paper's nearest wording is in § 5.2 ("a property that the request implies without naming it").
- **Omission bearing on § 6.** The I5 failure "stays when the bytes are given in hexadecimal and disappears when the listing shows the instructions", and the same tasks are solved at levels C to E, where code is given (§ 4.4). So the miss is tied to working from undecoded bytes without code, not to the relation alone. The failing edit also "writes the subtraction and the comparison that the compiler writes" (Fig. 11: `sub`, `cmp`, `cset`). The lower bound is enforced by the compiler's range-test idiom, where an unsigned compare after a subtraction catches values below the bound. Reading (checker's): the miss sits inside a compiler idiom the model otherwise reproduces. That supports "structure at this level" and qualifies "a relation the request implies but never names".
- **Omission: run-to-run variance.** On Toybox, two bits-only runs of Opus 5.5 solve 4 of the 17 changes in both runs and 16 in at least one (§ 4.6, § 5.4). The author: "One call per run therefore gives the rate of a model more reliably than the set of tasks it solves" (§ 4.1). This belongs with § 6's "competence carries across".
- § 6 "The authors with the strongest result": there is one author.

**Cousot and Cousot.**
- **T1 holds** as quoted: "an abstraction of their semantics", "up to a syntactic equivalence", "the simplest program whose semantics upper-approximates S", "the decompilation p[t[SP]] of its semantics", the correctness sentence and "part of the problematics". Compilation [22] and reverse engineering [31] are in the introduction's list of transformation techniques. The note reads the round trip as trivial on P/≡, and the definitions bear this out. P's own semantics qualifies, so p[SP] ⊑ P. p[SP] upper-approximates SP, so P ⊑ p[SP]. (Checker's derivation from T1's definitions.)
- **T2 holds** as quoted: formula (8), "all information is lost at once", and "reason upon the abstract interpretation using only" the concrete domain and "the image ... by the closure operator γ ∘ α". **File naming:** the author's site files this paper as `CousotCousot-JLP-v2-n4-p511--547-1992.pdf`, and "Abstract Interpretation Frameworks" (*J. Logic and Computation* 2(4), 511–547) as `…JLC-n2--3-p103--179-1992.pdf`. The two names look swapped. Do not cite the venue "as in the author's list"; it stays [U, memory: *Journal of Logic Programming* 13(2–3), 103–179, 1992].
- **FCA and abstract interpretation: one applied combination found.** Ivanović, Carro and Hermenegildo, "Automated Attribute Inference in Complex Service Workflows Based on Sharing Analysis" (IEEE SCC 2011) [C, oa.upm.es PDF]. Workflow attributes "are organized into contexts and concept lattices from Formal Concept Analysis (FCA)". The lattice becomes the input substitutions of a "sharing analysis, based on abstract interpretation" (CiaoPP), and the resulting abstract substitutions "are used to produce a result lattice". The paper uses the two side by side and does not identify FCA's closure with an abstract domain. Headline 2 and § 2 should narrow to: no source found ties FCA's Galois connection to abstract interpretation's in theory; one applied paper (2011) feeds a concept lattice into an abstract-interpretation analysis. The same paper states "The operator (•)'' is a closure that, when applied to a subset of objects, gives the concept that includes these objects". That backs § 2's [U, memory] line on closed sets as concepts. Searched: OpenAlex full text (both phrases, 49 hits, scanned by title) and web search, which also found no stated link for Ferré and Ridoux's logical concept analysis [U, search]. dblp (bot check) and the Semantic Scholar API (429) could not be queried, so Google Scholar coverage remains open.
- Dalla Preda and Giacobazzi: still blocked. iris.univr.it (the thesis PDF) and typeset.io both return 403.

**Nofre, Priestley and Alberts (T3).**
- **Holds:** the quotes and pages (p. 47 with n. 27, glossary pp. 17 and 24; p. 48; p. 57; p. 60; pp. 41 and 65; n. 1; n. 28).
- **Bemer's year:** n. 92 dates the same paper ("The Status of Automatic Programming for Scientific Problems", p. 115, the source of the p. 57 quote) to October 1957. Write 1957.
- **"Founding metaphor" is a reading.** T3 says translation "had become a central metaphor" "by the early 1950s" (p. 47). On T3's account, the language metaphor itself entered earlier, "at the end of the war as part of a cybernetic discourse" (p. 41). Headline 3: "central from the early 1950s (Nofre et al.)".
- **Omission, relevant to § 6 and Jules's addition** [C, T3 p. 41]. Burks and Stibitz "would describe programming as a form of communication, involving translation from human language into 'the language the machine can understand'". In the second half of the 1950s, "the language metaphor lost its anthropomorphic connotation and acquired a more abstract meaning, closely related to the formal languages of logic and linguistics". The earliest talk of translation put understanding on the machine's side, and the field then dropped it.
- **Omission, UNCOL.** It failed. Building it proved "much harder than expected": by 1961 the committee had only a first version of a proposal, and "one year later, the project ceased to exist" [C, T3 p. 60]. The reading "the role compiler IRs play today" should carry this.

**Decompilation figures.**
- **Hold:** DIRTY (66.4%, 75.8%, "technically impossible to recover"), DIRE 74.3%, the survey (405; 277 of 394; "ML has not displaced the classical pipeline"), Idioms (54.4% against 46.3%), Retypd, and the Phoenix and DREAM spot checks. Phoenix's 114% is 60 against 28 utilities passing the coreutils test suite.
- **T8:** 85.5%, 35.3% and 77.6% hold, but they are in § 6 (Effectiveness, Table 1), not § 4. Give the authors' own reading next to the note's. On 35.3%: "indicating that it still generalizes to unseen functions". Body-in-train covers "libraries, or code copied from another project".
- **Caliskan: overclaim.** 96% (100 programmers) and 83% (600) are the headline Google Code Jam figures, not figures for stripped, optimised binaries. Robustness to stripping, optimisation and basic obfuscation is claimed separately. Stripping symbols, without optimisation, lowers accuracy "by 24%" [C, A:1512.08546 full]. Rewrite § 2 to say "binaries" there, with the separate robustness claim. The reading (more than αO survives) holds.
- **Types are not all on the statistical side.** Headline 5 and the closing reading of § 5 ("Names and types are not carried") overreach for types. Retypd recovers types by rule. DIRE's abstract says decompilers "can reconstruct much of the information that is lost during the compilation process (e.g., structure and type information)". The survey calls type recovery "the clearest mixed region". DIRTY's "technically impossible" covers "comments, variable names, and custom variable types". Split the claim: structure, and types in part, by rule; names, comments and user-defined types statistically. Faultless's abstract also counts "control flow structuring" among what neural decompilers recover probabilistically.

**Behavioural evidence.**
- **Hold:** IRCoder ("nearly 4M" files; its IR is LLVM IR compiled from source, not binaries), Trex, Gagnon and others (also "comparable to embedding methods with training (39% and 34%)"), both Shang papers, 2011.10749, 2303.11143, the Large Byte Model, instruction alignment (ASE 2026), C-ing Clearly, and LLM Compiler (45% and 14%; "enhances the understanding").
- **Nova is weak as counter-evidence.** The quoted sentence is the motivation of a 2023 paper, about LLMs before its own training. Its result is that hierarchical attention and contrastive learning address the problem ("promising abilities on both assembly generation and understanding tasks"). Present it as a problem the paper sets out to fix, or drop it from "Against".
- **Interpretability:** one more web search (the arXiv API was rate-limited) again found no probing or sparse-autoencoder study on assembly or binaries. DeepCodeProbe (2407.08890) probes source-code models. ProRec (2405.19581) uses "probing" in another sense [U, search].

**Also confirmed:** RepresentationBench (Yi and Song, 6 December 2026) and its quotes; Katz and others; SEAM; the Denniston, Melton and Rodabaugh Festschrift comment.

**Not re-opened:** T4 (Rival), T5 (Kinder and others), T9, T10.

**Blocked this round:** dblp (bot check); the Semantic Scholar API and, late in the round, the arXiv API (429); iris.univr.it and typeset.io (403); the clairelegoues.com copy of T8 (404; the edmcman.github.io copy was read).
