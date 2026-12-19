# AI working on compiled code — research note

Research round, 2026-12-19. Topic (Jules, 2026-12-19): "there is now active research & implementation of AI directly modifying binaries after compiling a higher level language. We need to understand this."

**Marks.**
- **[C]** checked against a source opened in this round, named by its number in the source list (S-numbers). "As quoted in S…" means the wording was read in a named secondary source, not in the primary.
- **[C, A:number]** checked on arXiv; "abs" means the abstract page only (with arXiv's dates, comment and journal fields); "§" or "p." means the full text was read there. A venue is [C] only where the arXiv page or the venue's own page states it.
- **[U]** unverified. "[U, search]" means a search summary said so but the source was not opened; "[U, memory]" means not even that.
- **Reading:** my own inference from checked material. Not a claim of any source.

**Access.** arXiv, GitHub (API and raw files), anthropic.com, nature.com, darpa.mil, llvm.org, research.google, Hacker News (Algolia API), cgo.org and several blogs opened. aicyberchallenge.com refused (403). Reuters was not tried. Venue proceedings (ACM, IEEE) were not opened.

---

## Headlines

1. "AI modifying binaries after compilation" is several fields, not one. Six kinds are active: (a) optimising compiler output at the assembly or IR level; (b) learned decisions inside a compiler; (c) lifting binaries back up (decompilation), changing, recompiling; (d) patching or translating binaries; (e) generating machine code with no compiler at all; (f) proving properties of the compiled binary. Only (a), (c) and (d) change compiled code after compilation.
2. In production: the non-AI post-link optimisers (BOLT at Meta, Propeller at Google), ML decisions inside LLVM (MLGO), and AI results carried back into source (AlphaDev's sort routines, re-expressed in C++). AlphaEvolve's edit of compiler-generated IR is Google-internal work, checked by human experts. The LLM assembly optimisers, LLM decompilers and LLM binary translators are research.
3. The best result for LLMs as post-compilation optimisers (SuperCoder, 2025–26) works only by starting from the compiler's output. Given C alone, the same model "fails to produce any compilable code". The authors' own conclusion: LLMs "can act as superoptimizers building on compiler outputs, but cannot replace compilers themselves" [C, S6].
4. Correctness is the open problem. Most LLM work checks with tests. Tests miss things: an LLM decompiler can pass every shipped test and still behave differently, and can silently drop a known vulnerability [C, S12]. Formal checking (Alive2, equivalence checkers, proofs) covers small pieces or bounded cases.
5. Anthropic's Rattle (17 December 2026) is not AI modifying binaries. It is a verified language and compiler: proofs reach the executable's bytes, and the model's job is to write code, contracts and proofs, which a checker re-checks. Anthropic's October 2026 post proves no-crash properties *about* compiled RISC-V binaries; the post does not say the patches were made in the binary. Both are adjacent: verification at binary level, not modification at binary level (§0).
6. On the role of the source language, the views found split. One line holds that source is becoming an intermediate representation and may disappear (McCormack; Musk's claim). The other holds that source, or a contract, stays the thing that defines correctness and that humans review (the SuperCoder setup, Rattle's threat model, critics of Musk). Quotations in §4.

---

## 0. Anthropic: Rattle, and proofs on compiled binaries

The brief called it a "vibe language". Word test: no Rattle document opened uses "vibe" [C, S1, S2, S3, S4, S5]. Anthropic's own words: "a Rust-like, dependently-typed language" [C, S1].

### Rattle

- **What and when.** Repository `anthropics/rattle`, created 17 December 2026, single commit "Initial release" by Sujay Jayakar [C, S1, GitHub API]. Apache 2.0, "Copyright 2026 Anthropic PBC". "Research preview. Not maintained and not accepting contributions." [C, S1]. No announcement post was found on anthropic.com/news [C, the news page holds no "Rattle"]; secondary outlets date it 17 December [U, search].
- **Three parts** [C, S1]: Rattle (compiler, program logic, standard library); AnTT, "the dependent type theory and proof assistant in which contracts and proofs are written"; a formal model of x86 processors and Linux processes, in Lean and AnTT.
- **How it works** [C, S1]: functions carry `requires` and `ensures` contracts written in AnTT. "Rattle has fully defined formal semantics on its MIR, the compiler's intermediate representation, and a function's contracts are lifted into proof obligations over its MIR. The compiler then lowers MIR into an x86 Linux executable via its verified backends, and each backend has to prove that it preserves the original program's semantics. Because the surface language does not currently have defined semantics, the frontend's compilation of Rattle source to MIR is trusted."
- **Claims** [C, S1]: "end-to-end verification of general-purpose programs, all the way down to their executable's bytes"; "a fully verified, self-hosted O3 backend that is competitive with LLVM O3". The speed figures are stated as aims: "Rattle aims for 10x faster debug builds than Rust … with less than 100ms from an edit to a binary in incremental mode." Some secondary outlets report these as achieved [U, search]. Demos: a verified compiler for a small expression language, a verified zlib "about 1.5x as fast as libdeflate" in "our preliminary benchmark", a verified ray tracer; Mathlib translated into AnTT; Linux booting on the x86 model.
- **Why** [C, S1]: "We believe formal verification of programs is a critical technology for enabling the correct and secure development of software when LLMs write most code." The design is meant to scale "with increasing model intelligence, where smarter models can assist with mechanizing the proofs".
- **Caveats stated** [C, S1, S3]: "Please do not use either for production use cases"; "Our proofs end at a model of x86 and Linux, whose match with the real ones is tested, not proved"; the `rattle` executable itself is not verified; x86-64 Linux only. Trusted: AnTT's kernel ("no person has read the kernel line by line"), the front end, the definitions, the machine model, the driver, the build. Known holes listed, including stale caches that have let AnTT accept false statements, and "Misleading contracts: A contract can say less than it appears to, without any warning."
- **What the model does.** The repo gives an AI model two "skills" [C, S1, S4]. The Rattle skill: "Write, prove and speed up Rattle programs"; the loop is write spec, code and contracts, build, read the open goals, add invariants and lemmas. "Never get a pass by weakening a contract, strengthening a `requires`, or adding `proved = False`, `unproved` or `axioms`, unless you were asked to." [C, S4]. For speed: "Read O3's notes and the disassembly" and "Use `asm fn` last, for whole loops" [C, S4 large.md]. An `asm fn` is "an ordinary function with machine code that is proved to give the same answer" as a Rattle reference body under one contract [C, S5].
- **Settled question (Jules):** do the guide or skills have the model change code at any level after compilation? No. The skills have the model write source, contracts and proofs, read the compiler's notes and disassembly as feedback, and, last, write machine code *inside the source* as an `asm fn`, proved against its contract before it is compiled in [C, S4, S5]. The guide lists inline `asm!` as absent from the language; machine code enters only through a verified `asm fn` [C, S2 GUIDE.md "What is missing"]. Nothing in the guide or skills edits the compiled executable.
- **AI elsewhere in Rattle** [C, S3 THREAT_MODEL_DETAILS "How it has been tested"]: AI agents attacked the trait solver, fuzzed the backend, reviewed how contracts are stated, attacked the prover; "AnTT reports that AI agents wrote it [the new kernel] in December 2026", and the elaborator too; "In December 2026, AI agents then read nearly all of this tree … they found no verdict that is false of its MIR, and no miscompilation in a proved build's backend. They did find about 40 bugs in the front end". "Every search has found something, so expect more."
- **Early independent reactions.** Hacker News, 18 December 2026: "Anthropic's Rattle Language", 662 points, 381 comments [C, S30]. Anonymous comments include "I've had a theory for a while that the labs would start releasing their own languages. None of them will be created for humans to ever learn" and a call for "a 4th pillar … 'human understanding'" [C, S30]. Modestas Valauskas, "Three bugs in Anthropic's verified Rattle parser" (19 December 2026): three programs wrongly rejected; "Formal verification proves that a parser does what its specification says. It can't prove that the specification says what its authors meant." [C, S31]. The trade press (Analytics India, HackerNoon, OfficeChai) was not opened [U].

### "LLMs are making formal software verification feasible at a much larger scale" (anthropic.com, 22 October 2026)

- Frontier Red Team, with the company Theorem [C, S7]. Claude "proved that there are no crashes on any input (up to 64 MB) for 239 entry points across 123 different OSS-Fuzz libraries. These proofs operate on the compiled RISC-V instructions (i.e., executable binaries), and they comprise about 180 million lines of Rocq" [C, S7].
- Method [C, S7]: "The open-source library and its existing fuzz test are compiled to a RISC-V executable. This executable, along with Theorem's RISC-V and OS formal semantics and the desired no-crash property, mechanically yield a specification the proof must satisfy. Claude writes the proof; the Rocq kernel checks it". Tests become the specification: "converting their preexisting compilable test suites into a spec by encoding the rule 'this test suite always passes'".
- **Settled question (Jules): where were the patches made?** The post's words: "we let Claude fix the bugs it found: it patched the code, which caused the spec to be regenerated with that patched code, and then Claude proceeded to prove that new spec." [C, S7, "Finding and fixing bugs"]. Footnote 6: "Note this leaves open the door to reward hacking. … In this context, Claude could make any theorem provable by rewriting the program into one that trivially never crashes. To discourage this, we penalized any patch and offered extra credit for proving which inputs it changes and how few they are. We also logged and audited the patches for these failure modes." [C, S7]. **The post does not say whether "the code" means source or binary.** Reading: the spec is generated from the compiled executable, and a patch "caused the spec to be regenerated", which fits a source patch followed by recompilation; the bugs found are "in the process of being filed upstream" [C, S7], which is source-level work. Theorem's own enrolment skill treats patches as `git diff` files and a maintainer's `patch_style.md` [C, S8], again source. But the post does not state it, so it stays a reading.
- Why binary level [C, S7]: "this can be achieved at scale by using generic specs and working at the binary level, sidestepping the need to rewrite entire codebases in another language."
- Caveats [C, S7, "Limitations"]: "'Formally verified' does not mean 'bug-free.'"; "a proof checker can't tell you whether your spec matches reality"; proofs are about "single-threaded, static RISC-V binaries linked against musl libc", while "most people run these libraries on x86 or ARM"; ASan does not catch all memory bugs. Theorem's proof repository: "Each proof is about compiled binaries, not source code" [C, S8].
- The post (22 October) predates Rattle and does not name it [C, S7]. Rattle's top README, compiler README, threat model and related-work file do not mention Theorem, OSS-Fuzz or RISC-V [C, S1–S3, grep].

### Is either "AI modifying binaries after compilation"?

No, on the texts. Rattle verifies the compiler's translation and lets the model write proofs and, inside the source, proved machine code. The October post has the model write proofs about binaries; the patches it made are to "the code", not stated to be binary edits. Both sit in kind (f) below: verification at binary level. Reading: their shared move is to make the compiled artefact, not the source, the object a proof speaks about, while the human-facing thing stays a specification (contracts in Rattle, fuzz tests turned into specs in the post).

A third Anthropic item, adjacent again: "Building a C compiler with a team of parallel Claudes" (Nicholas Carlini, 5 February 2026). Sixteen agents, "nearly 2,000 Claude Code sessions and $20,000 in API costs", produced "a 100,000-line compiler that can build Linux 6.9 on x86, ARM, and RISC-V" [C, S9]. Stated limits: no own assembler and linker; "Even with all optimizations enabled, it outputs less efficient code than GCC with all optimizations disabled." [C, S9]. AI writing a compiler, not AI editing compiled code. (Anthropic's 20 October 2026 attack-surface post works on source code and is not this topic [C, S10].)

---

## 1. Map of the field

### (a) Optimising compiled code: assembly and IR

- **Superoptimisation, non-AI line.** STOKE (Schkufza, Sharma, Aiken; ASPLOS 2013): "loop-free, binary superoptimization" as stochastic search (MCMC); starting from llvm -O0 binaries it matches or beats gcc full optimisation, "in some cases, expert handwritten assembly" [C, A:1211.0557 abs].
- **AlphaDev** (DeepMind; *Nature* 618, 257–263, published 7 June 2023). Sorting as a single-player "AssemblyGame": an RL agent picks assembly instructions; reward is correctness on test sequences plus latency [C, S11]. Found the "AlphaDev swap move" and "copy move", each saving one instruction [C, S11]. Adoption went back up: "We reverse engineered the low-level assembly sorting algorithms discovered by AlphaDev for sort 3, sort 4 and sort 5 to C++", then included in LLVM libc++ [C, S11]. Reception: Cassio Neri (July 2023) gives "two counterexamples" to the claim that no shorter sort-3 program exists, and a plain C/C++ version faster than AlphaDev's [C, A:2307.14503 abs]. Justine Tunney's critique [U, search].
- **AlphaEvolve** (DeepMind white paper, June 2025), §3.3.4 "Directly optimizing compiler-generated code": AlphaEvolve edited "the XLA-generated IRs encapsulating the FlashAttention kernel"; "the IR is designed for debugging purposes rather than for direct editing by developers"; kernel sped up 32%, pre- and postprocessing 15% [C, A:2506.13131 p. §3.3.4]. Checked "against the reference (unmodified) code on randomized inputs", and "The final version of the code was rigorously confirmed by human experts to be correct for all possible inputs." [C, same]. Future stated: "incorporating AlphaEvolve into the compiler workflow itself" [C, same].
- **SuperCoder** (Wei, Suresh, Tan, Xu, Singh, Wang, Aiken; Stanford, UIUC, CMU, Nanjing; arXiv May 2025, v4 August 2026; venue not stated on arXiv). "Post-compiler assembly superoptimization: starting from gcc -O3 output". 8,072 programs averaging 130 lines. Best untuned model, Claude Opus 4: 51.5% test-passing, 1.43× over gcc -O3. RL-tuned Qwen2.5-Coder-7B: 95.0% correctness, 1.46× [C, A:2505.11480 abs and v4 text]. Direct from C, without the gcc baseline, it "fails to produce any compilable code" [C, v4 §6].
- **LLMs on LLVM IR with formal checking.** LLM-Vectorizer (Taneja and others, 2024): vectorised code 1.1× to 9.4× over compilers; checked with Alive2, "a leading bounded translation validation tool"; "able to verify 38.2% of vectorizations as correct" [C, A:2406.04693 abs]. LLM-VeriOpt (Fang, Kang, Rocha, Ainsworth, Mukhanov; CGO 2026) [C, S13 title and authors]; uses Alive2 results in the RL reward [U, search]. IntOpt (February 2026) separates "high-level optimization intent from low-level analysis and transformation" [C, A:2602.18511 abs]; its figures [U, search].

### (b) Learned decisions inside the compiler

- **MLGO** (Google; Trofin and others, January 2021): ML replaces LLVM's inlining-for-size heuristic, "up to 7% size reduction" over -Oz; "available in the main LLVM repository" [C, A:2101.04808 abs]. LLVM's docs now list "Inlining for size" and "Register allocation (LLVM greedy eviction heuristic) for performance" [C, S14]. Design rule: "we first separate correctness - preserving decisions from optimization decisions" [C, S14]; the model only makes the latter. Deployment in Chrome, Android or Fuchsia builds [U, memory].
- **Meta's LLM line.** "Large Language Models for Compiler Optimization" (September 2023): a 7B model reads unoptimised LLVM IR and outputs compiler options; 3.0% fewer instructions than the compiler; it generated compilable code 91% of the time and matched the compiler's output 70% [C, A:2309.07062 abs]. "Meta Large Language Model Compiler" (June 2024): Code Llama trained further on "546 billion tokens of LLVM-IR and assembly code"; 7B and 13B; "77% of the optimising potential of an autotuning search, and 45% disassembly round trip (14% exact match)" [C, A:2407.02524 abs].

### (c) Lifting binaries back up: decompilation, change, recompile

- **LLM4Decompile** (EMNLP 2024): open models 1.3B–33B; beat GPT-4o and Ghidra "by over 100% in terms of re-executability rate" on their benchmarks [C, A:2403.05286 abs]. Followed by Decompile-Bench (two million binary–source pairs, 2025) [C, A:2505.12668 abs] and SK2Decompile (two phases: structure, then names, 2025) [C, A:2509.22114 abs].
- **Agents plus checks** (April 2026): parse, compile, then test; 84–97% re-executability on ExeBench; "compile-only approaches achieve 0% behavioral correctness despite 91-99% compilation rates" [C, A:2604.23940 abs].
- **SCRIBE** (EuroS&P 2026): decompile, patch at source level, recompile, with "binary-aware" repair of decompiler errors; "patch 13 of 14 real-world CVEs without access to the original source code"; three LLMs writing source-level patches through it "all three achieved 100% success" [C, A:2605.02121 abs].

### (d) Patching and translating binaries

- **DARPA AMP** (Assured Micropatching): "rapid patching of legacy binaries in mission critical systems, including the cases where the original source code version and/or build process is not available"; "minimal-change binary micropatches" with reasoning and testing for "noninterference" [C, S15]. Not an LLM programme as stated on the page; start date [U].
- **DARPA AIxCC** (final at DEF CON, 8 August 2025; Team Atlanta won): AI systems found and patched vulnerabilities in **source** codebases; real vulnerabilities found were in "C codebases" and "Java codebases"; 54 synthetic vulnerabilities found, 43 patched [C, S16]. Not binary patching. Reading: the brief's lead was worth checking; it does not belong in kind (d).
- **Assembly-to-assembly translation with LLMs.** Guess & Sketch (2023; LM plus symbolic solver for equivalence on basic blocks) [C, A:2309.14396 abs]. CRT (November 2024; x86 to ARM and RISC-V; 79.25% and 88.68% accuracy) [C, A:2411.16341 abs]. Guaranteed Guess (June 2025; tests with >98% coverage; 99% on HumanEval programs, 49% on BringupBench) [C, A:2506.14606 abs]. "No More Translation at Runtime" (EuroSys '26): static x86-64 to AArch64 by LLM, with a "semantic verification" step on split snippets [C, A:2610.05999 abs and comment].

### (e) Machine code without a compiler

- Musk at an xAI all-hands, February 2026: "you don't even bother doing coding. The AI will just create the binary directly." and "AI can create a much more efficient binary than can be done by any compiler." [C, as quoted in S18, which cites Reuters; Reuters not opened].
- Drew McCormack, "The LLM is the compiler" (9 June 2026): a Claude Code skill that hand-compiles small C programs to ARM64 assembly; the model fumbled "the stack-frame arithmetic" until given a calculator script; "As a way to actually build software today, it's a toy." [C, S19].
- SuperCoder's direct-from-C result (above) is the measured counter-case [C, A:2505.11480 v4 §6].

### (f) Proving things about compiled code

- Anthropic and Theorem's binary-level proofs; Rattle's verified backend (§0). The established background, CompCert (verified compiler) and Alive2 (translation validation for LLVM; "Translation validation plugins for clang and LLVM's `opt`") [C, S17 for Alive2; CompCert named in S1's acknowledgements].

### Non-AI baseline: post-link optimisers (deployed)

- **BOLT** (Meta; Panchenko, Auler, Nell, Ottoni; arXiv 2018): "a post-link optimizer built on top of the LLVM framework", using sampled profiles; up to 8.0% on data-centre workloads, up to 20.4% on GCC and Clang on top of FDO and LTO [C, A:1807.06735 abs]. Venue CGO 2019 [U, memory].
- **Propeller** (Google; ASPLOS 2023): "relinking the binary using precise profiles instead of rewriting the binary"; "deployed to production at Google with over tens of millions of cores executing Propeller optimized code at any time"; comparable to BOLT with 30–70% less memory [C, S20].
- Reading: these are the deployed form of "modify after compilation". They change layout, not meaning, which is why they are trusted.

---

## 2. Who (summary)

DeepMind (AlphaDev, AlphaEvolve); Google compiler teams (MLGO, Propeller); Meta (BOLT; Cummins, Leather and others on LLM Compiler); Stanford's Aiken group (STOKE 2013 to SuperCoder 2025–26); the LLM-Vectorizer authors (Taneja, Lahiri and others; affiliation [U, memory: Microsoft Research]); the SCRIBE authors (Dai, Wang, Bianchi and others; affiliations [U]); decompilation groups behind LLM4Decompile (Tan, Zhang and others); DARPA (AMP, AIxCC); Anthropic with Theorem (binary-level proofs, Rattle). Details and caveats sit with each work in §1.

---

## 3. Correctness: how a changed binary is checked

- **Tests.** The common method. SuperCoder: "Since verifying this property is undecidable in general, we approximate equivalence using a finite test set"; "existing assembly equivalence checkers cannot handle the complex control flow in our dataset"; mitigated "with 96.2% line coverage" [C, A:2505.11480 v4 §3, §6]. AlphaDev: correctness reward from test sequences; released routines with "exhaustive tests" [C, S11]. Guaranteed Guess: coverage above 98% [C, A:2506.14606 abs].
- **Differential testing and fuzzing.** Decompile-Diverge (AAAI 2027): fuzz the original, replay on the decompiled code. "5.4% of candidates that pass all provided tests still diverge on fuzzer-generated inputs (up to 13% …)"; LLM4Decompile "lifts Ghidra's build rate from 75% to 90%, while behavioral match rate falls from 74% to 62%"; "the known crash no longer reproduces in up to 8.7% of functions" [C, A:2609.05370 abs]. Rattle's backend was fuzzed against its MIR interpreter [C, S3]. Carlini's compiler used GCC "as an online known-good compiler oracle" [C, S9].
- **Equivalence checking and translation validation.** STOKE verified its rewrites formally, which SuperCoder notes "restrict[s] them to date to small, loop-free programs" [C, A:2505.11480 v4 §2]. Alive2 is bounded and "does not support inter-procedural transformations" [C, S17]; LLM-Vectorizer verified 38.2% [C, A:2406.04693 abs]. Guess & Sketch passes LM alignment to a symbolic solver [C, A:2309.14396 abs].
- **Formal proof.** Verified compilation (CompCert; Rattle's backend, whose theorem "carries them down to the executable") [C, S2]. Proof on the binary itself (Anthropic/Theorem) [C, S7].
- **Human review.** AlphaEvolve's IR edit was "rigorously confirmed by human experts" [C, A:2506.13131 §3.3.4].
- **Separation by design.** MLGO lets the model make only optimisation decisions, never correctness ones [C, S14]. Post-link optimisers change layout only [C, S20; Reading].

**Known failure modes.**
- Tests underdetermine: passing programs that differ elsewhere (above).
- Clean output hides uncertainty: LLM decompilers replace "the visible unknowns traditional tools leave behind" with "introduced fields, types, callees, and guards" [C, A:2609.05370 abs].
- Specification gaps: a verified parser that rejects valid programs, because the specification says something slightly different from what was meant [C, S31]; "A contract can say less than it appears to" [C, S3]; "a proof checker can't tell you whether your spec matches reality" [C, S7].
- Reward hacking: making the theorem trivial by rewriting the program [C, S7 fn. 6]; Rattle's skill forbids weakening contracts to pass [C, S4].
- Machine model gaps: proofs end at a model of x86 or RISC-V and Linux, tested, not proved [C, S1, S7].
- Bookkeeping errors in model-written assembly: stack offsets, alignment [C, S19].

---

## 4. The role of the high-level language — views in their own words

**Source becoming an intermediate layer, or going away.**
- Drew McCormack: "The source code is becoming an intermediate representation that humans glance at at best." "Maybe at some point the LLM just compiles our intent straight down to machine code that runs on the device, and the language disappears." And, for DSLs: "if an LLM is doing the compiling, you're no longer required to write in a language a compiler understands. You can invent your own." [C, S19].
- Elon Musk (as quoted): "The AI will just create the binary directly." [C, as quoted in S18].
- An anonymous Hacker News commenter on Rattle: "None of them will be created for humans to ever learn" [C, S30].

**Source, or a contract, staying as the specification.**
- SuperCoder's set-up makes the source the reference: "We assume the semantics-preserving nature of the compilation process … so that the behavior of the assembly program is identical to that of the source program"; correct means matching the source's behaviour on tests [C, A:2505.11480 v4 §3]. Conclusion: "LLMs can act as superoptimizers building on compiler outputs, but cannot replace compilers themselves." [C, §6].
- Rattle: the human-facing object is the contract. "You still need to review the contracts and specifications" [C, S3]; open question: "How can we make contracts legible to human readers that aren't familiar with AnTT?" [C, S1]. The source-to-MIR step is trusted because "the surface language does not currently have defined semantics" [C, S1].
- Anthropic's October post: the developers' own tests become the spec, and the binary is what is proved, "sidestepping the need to rewrite entire codebases in another language" [C, S7].
- Tirtha, "Why 'Skip the Code, Ship the Binary' Is a Category Error" (16 February 2026): "A compiler is a semantics-preserving transformer: it operates on a formal language with a specification, and its output is checkable against that specification. An LLM is an inference engine that produces plausible continuations of token sequences with no inherent correctness guarantee." [C, S18].
- Enrico Santagati, "The Governor Module Problem" (18 February 2026): writing binaries directly "removes the artifact we've used to maintain trust for fifty years"; "Source code has been our primary artifact of trust for decades … When AI becomes the dominant producer of code, that artifact stops being the source and starts being the system that governs generation." [C, S21]. A middle position: trust moves from source to verification and constraint.

**Practice, without a stated view.**
- AlphaDev's assembly was "reverse engineered … to C++" before it entered libc++ [C, S11]. AlphaEvolve calls the IR "designed for debugging purposes rather than for direct editing by developers" [C, A:2506.13131]. Reading: in both cases the deployed result was brought back to, or checked against, a human-reviewable level.

Not found: a paper from the compiler-research groups that states, as its thesis, that the source language becomes a specification once models work on IR or binaries. The nearest are SuperCoder's set-up and Rattle's contracts. Several 2026 blog posts on "specs are the new code" (The Shape of Code; Testify) are about natural language to source, not binaries, and were not opened [U, search].

---

## Open checks

1. Musk's words at the primary: the Reuters report, or a recording.
2. Whether the October post's patches were source patches: Theorem's write-up (theorem.dev/blog/verified-software-stack, theorem.dev/oss-verify) or the released proofs' provenance records may say.
3. Venues not stated on arXiv: SuperCoder; Guaranteed Guess (Findings of EMNLP 2025 [U]); Guess & Sketch (ICLR 2024 [U]); BOLT (CGO 2019 [U]).
4. MLGO production deployment (which products, which passes).
5. LLM-VeriOpt's method from the paper itself (PDF at samainsworth.github.io).
6. Justine Tunney's AlphaDev critique (justine.lol/sorting).
7. Rattle's own README for the expression compiler and zlib, if a page leans on those demos.

## Sources opened

- S1 `github.com/anthropics/rattle` README.md (raw), and GitHub API repository and commit metadata.
- S2 `rattle/README.md`; `rattle/docs/GUIDE.md` (grepped for binary, asm, disassembly, "What is missing").
- S3 `rattle/docs/THREAT_MODEL.md` (read); `rattle/docs/THREAT_MODEL_DETAILS.md` ("How it has been tested" and following).
- S4 `skills/rattle/SKILL.md`; `skills/rattle/references/large.md`; `AGENTS.md`.
- S5 `rattle/logic/assembly/README.md`.
- S6 SuperCoder, arXiv 2505.11480, abstract and v4 HTML (§§2, 3, 6).
- S7 Anthropic, "LLMs are making formal software verification feasible at a much larger scale", 22 October 2026, anthropic.com/research/formal-verification (full text incl. footnotes and Limitations).
- S8 Theorem: `github.com/theorem-labs/oss-verify-proofs` README; `theorem-labs/oss-verify/.claude/skills/add-project/SKILL.md`.
- S9 Anthropic, "Building a C compiler with a team of parallel Claudes", Nicholas Carlini, 5 February 2026.
- S10 Anthropic, "Using Claude to reduce the attack surface of code", Chris Rohlf, 20 October 2026 (opening only).
- S11 Mankowitz and others, "Faster sorting algorithms discovered using deep reinforcement learning", *Nature* 618 (2023), nature.com full text.
- S12 = A:2609.05370 (Decompile-Diverge), abstract.
- S13 CGO 2026 programme page for LLM-VeriOpt (title, authors).
- S14 LLVM documentation, "MLGO", llvm.org/docs/MLGO.html.
- S15 DARPA, Assured Micropatching (AMP) programme page.
- S16 DARPA news, "AI Cyber Challenge marks pivotal inflection point for cyber defense", 8 August 2025.
- S17 Alive2 README, github.com/AliveToolkit/alive2.
- S18 Tirtha, "Why 'Skip the Code, Ship the Binary' Is a Category Error", engrlog.substack.com, 16 February 2026.
- S19 Drew McCormack, "The LLM is the compiler", mentalfaculty.com, 9 June 2026.
- S20 Google Research publication page, "Propeller: A Profile Guided, Relinking Optimizer for Warehouse-Scale Applications" (abstract).
- S21 Enrico Santagati, "The Governor Module Problem: Trust, Control, and AI-Generated Code", es617.github.io, 18 February 2026.
- S30 Hacker News item 50953345 (Algolia API: title, points, top-level comments).
- S31 Modestas Valauskas, "Three bugs in Anthropic's verified Rattle parser", modulovalue.com, 19 December 2026.
- arXiv abstracts opened: 1211.0557, 1807.06735, 2101.04808, 2307.14503, 2309.07062, 2309.14396, 2403.05286, 2406.04693, 2407.02524, 2411.16341, 2505.11480, 2505.12668, 2506.13131 (and PDF §3.3.4), 2506.14606, 2509.22114, 2602.18511, 2604.23940, 2605.02121, 2609.05370, 2610.05999.

## Blocked or not opened

- aicyberchallenge.com (403). Reuters (not tried). HackerNoon, Analytics India Magazine, OfficeChai, explainx.ai on Rattle (not opened). justine.lol/sorting (not opened). ACM and IEEE proceedings pages (not opened).

## Placement options (options, not decisions)

1. **The machine-language experiment** (`plan/small-model-experiments/machine-language-experiment.md`). Its "Prior work" list can drop several [U] marks: AlphaDev, STOKE and LLM Compiler are checked here. Two findings bear on its design: SuperCoder's models fail without a compiler's output to start from, and test-only checking lets behaviour drift. Rattle's `asm fn` (machine code proved against a reference body under one contract) is a worked form of the experiment's "library as new instructions" option.
2. **The programming-languages note** (`submissions/programming-languages-practice-research.md`, §6 Tests and specifications). The §4 quotations here are live material on whether source becomes a specification. The October post's "tests into specs" and Rattle's contracts are concrete cases of Turner's "correctness jurisdiction" moving between artefacts.
3. **The glossary's "bottom line"** (machine code under a programming language). Nothing here changes it. If anything, the field shows models working near the bottom line only when a higher level, source or contract, says what correct means.
4. **An AI subject, later.** A short section on "AI below the source line" could hold the six kinds and the correctness picture, as headlines. No page by default.
5. **The 2026-04-11 post "Let's talk software languages"** is Jules's; no proposal.

No person pages proposed. Names checked against `docs/`: none of the principals here have pages; `wheeler-d` is David Wheeler of the first assembler, not related.

## Discard list

- Per-benchmark figures beyond the headline ones (CRT's per-target accuracies, SK2Decompile's gains, IntOpt's speedups).
- The AlphaDev sort-3 instruction-count dispute beyond one line: a detail, not a headline.
- Rattle's Mathlib and Riemann-hypothesis demos, and Linux booting on the x86 model: impressive, off this topic.
- The attack-surface post (source-level).
- AIxCC beyond the one line that it is source-level.
- GPU-kernel optimisation by LLMs (CUDA): source-level, a neighbouring field.

## Cold check (2026-12-19)

A second researcher re-opened the sources: Rattle's README, `rattle/README.md`, GUIDE, THREAT_MODEL and THREAT_MODEL_DETAILS, `logic/assembly/README.md`, both skills (`rattle` with its three references, `antt`), `AGENTS.md`, `examples/zlib/README.md`, `compiler/syntax/README.md` and the GitHub API; the 22 October post with its footnotes, its appendix PDF (updated 17 November 2026), Theorem's proofs README, enrolment skill and maintainer questions, theorem.dev/oss-verify and theorem.dev/blog/verified-software-stack; SuperCoder's abstract and v4; AlphaEvolve's PDF §3.3.4; AlphaDev in *Nature*; the arXiv abstracts; the McCormack, Tirtha, Santagati, Valauskas and Tunney posts; Hacker News (Algolia); Carlini's post; the MLGO docs; DARPA's AIxCC news. Most [C] claims hold as written, and the settled answer on Rattle stands. These corrections apply over the note:

**Rattle (§0)**
- **The settled question holds.** Nothing in the README, guide, threat model or either skill has the model edit the compiled executable. The disassembly is read as feedback only (`large.md` step 9).
- **`asm fn`, worded more exactly.** "Proved against a reference body" is loose. The guide: an `asm fn` "contains machine code that is verified against its contract" (GUIDE, Inline assembly). The assembly README: "The code and the reference meet one contract, which allows one answer. So they agree wherever the `requires` holds, unless one aborts". Both are proved against one contract that fixes a single answer, and agreement with the reference follows from that. The zlib demo words it as "both the machine code and the body are proven equal to a twin" (a spec function). Also: "An unproved build runs the reference", so the machine code enters only a proved build. Correct the §0 bullet and placement option 1 to match.
- **An ellipsis hides a qualifier.** The THREAT_MODEL_DETAILS quote drops "though not AnTT or the model of x86-64. Without foreign code," before "they found no verdict that is false of its MIR". Restore "Without foreign code", and note that the audit did not cover AnTT or the x86 model. In the same way, the backend's theorem carries proofs down to the executable "for programs without foreign code" (`rattle/README.md`). §3's quote should keep that.
- **The front end, worth one line** (it bears on §4). THREAT_MODEL: the front end "silently miscompiles some programs", and "These programs can still be verified, since the proof describes the MIR that the front end produced rather than the source as you read it". The parser itself "is proved to agree with the grammar in `specs/Grammar.antt`" (`compiler/syntax/README.md`); that is what Valauskas's "verified parser" refers to. The lowering from source to MIR as a whole is trusted.
- **What matches.** The repo metadata, the three parts, the MIR paragraph, the aims, demos and caveats, the skill quotes, and "Every search has found something, so expect more" all match. No Rattle file opened contains "vibe". Rattle's files, `RELATED_WORK.md` included, do not name Theorem, OSS-Fuzz, RISC-V or Rocq. The anthropic.com news, research and engineering listings hold no "Rattle". A listing page is weak evidence that no post exists.

**The 22 October post (§0)**
- **The "upstream" support is misattached.** "In the process of being filed upstream" belongs to the other case study, the Linux kernel's zlib and "half a dozen other widely used libraries" ("we found some minor (unexploitable) bugs in corner cases, which are in the process of being filed upstream"). It is not about the OSS-Fuzz patches. Drop it as support for the source-patch reading.
- **Theorem's `git diff` patches are mutants, not fixes.** In the enrolment skill, a `git diff` patch is a planted breakage that shows a property can fail: "A change of several lines can be a patch: save it with `git diff` into one directory for all such patches, and set `mutants` in `project.yaml` to it." It says nothing about where fixes are made. `patch_style.md` is the maintainer's guidance for patches that "our AI" writes when it sends a report. That belongs to the later OSS Verify programme ("Findings and patches are generated by AI models, and we don't promise that a person reviews them before we send them", theorem.dev/oss-verify), not to the October experiment. Keep it at most as an indirect hint.
- **What remains.** The post's words on patches: "Claude successfully patched the bugs it found and then proved…"; "it patched the code, which caused the spec to be regenerated with that patched code"; fn. 6, "rewriting the program"; "Claude's complete Rocq proofs for fuzz tests that did not require patching"; "we are not releasing proofs that may reveal an unpatched bug in the open-source software". None says source or binary. Neither the appendix nor Theorem's two pages do either. The reading (a source patch, then recompilation) stays a reading, on thinner support. What is left of the support: the spec is "mechanically" yielded from the compiled executable, so a regenerated spec implies a rebuilt executable. Open check 2 stays open.
- **Quotes.** Footnote 6 matches. In the method quote, the sentence ends "checks it against the specification", and the note cuts it without an ellipsis.
- **Missed: proofs on x86 binaries, and of correctness, not only no-crash.** Headline 5 and §0 say only that the post proves no-crash properties about RISC-V binaries. The post also has Claude write a spec of RFC 1950 and prove the Linux kernel's zlib against it, "at the binary level, except instead of RISC-V, Claude directly proved the x86-compiled binary using Claude-generated (and heavily tested) formal semantics of the x86 ISA". Footnote 7 adds that generating those semantics "identified hundreds of mistakes in the official reference documentation". For cpp-httplib, Claude had to prove "(on machine code!)" that libc++'s red-black tree keeps its depth logarithmic. Add one sentence. Rattle's zlib demo, proved down to the x86 executable, is a parallel, not a link: neither text names the other.
- **Appendix detail, if needed.** The OSS-Fuzz theorem covers two binaries, the ASan build and the plain one. Neither crashes, and both produce the same read/write trace (appendix, "What our OSS-Fuzz proofs prove").

**SuperCoder (headline 3, §1a, §3, §4)**
- **What holds.** The figures, the authors and their affiliations (Stanford, UIUC, CMU, Nanjing) and v4 (8 August 2026) hold. "We assume…" and "undecidable" are in §3.1. The direct-from-C result and the "cannot replace compilers" sentence are in §6 Discussion, not in a conclusion section.
- **The hedge has to travel with the quote.** The full sentence: "These results indicate that, at least in their current state, LLMs can act as superoptimizers building on compiler outputs, but cannot replace compilers themselves." Headline 3 and §4 drop "at least in their current state".
- **"Fails to produce any compilable code" is said of SuperCoder (the tuned 7B model) only.** For llm-compiler-13b and the Claude models the paper says "Similar degradation occurs", not zero. Headline 3's "works only by starting from the compiler's output" overgeneralises. Write that performance drops sharply without the compiler's output, and the tuned model fails entirely.
- **"The best result" is a ranking no source makes.** Write "the largest benchmark study found". Scope: the programs are CodeNet competitive-programming submissions (§3.2), and the evaluation set has 200 of them.

**Decompile-Diverge (headline 4, §3).** The 5.4%, "up to 13%", 75→90 and 74→62, "up to 8.7%" and "visible unknowns" all match the abstract (Liu, Raff, Micinski; v2 11 December 2026; AAAI 2027 per arXiv). Add: DecompilAI (Gosavi, December 2026) [C, A:2612.11061 abs] finds that "8-33% of the outputs of five open models that pass every shipped test still behave differently" on HumanEval-Decompile. The 5.4% is an average across systems and corpora, not a ceiling.

**AlphaDev and AlphaEvolve (headline 2, §1a)**
- **AlphaDev's route into libc++ holds.** "We reverse engineered … to C++"; the algorithms "were sent for review and have officially been included in the libc++ standard sorting library" (*Nature*, "Libc++ sort patch").
- **AlphaDev does not optimise compiled code.** It "discovered small sorting algorithms from scratch", and "AlphaDev builds an assembly program from scratch, from an initially unordered set of instructions". Only the AlphaDev-S warm-start variant begins from "a near-optimal sorted program". It belongs in (e), machine code without a compiler at a tiny scale, or in (a) as a stated exception.
- **AlphaEvolve's quotes in §3.3.4 all match, but headline 2 lists the work under "In production".** The paper says the IR was optimised for "a highly impactful transformer model used for inference at scale on GPUs", and speaks only of "the potential of incorporating discovered optimizations into existing compilers". It does not say the edited IR was deployed. Move it out of "In production".
- **Tunney, now opened** ("Understanding DeepMind's Sorting Algorithm", justine.lol/sorting, 12 June 2023). It is an explainer, critical of DeepMind's presentation and not of the result. The published "move37" kernel "isn't actually a sorting function", and "It would have been nice if the paper and blog post had mentioned that". Open check 6 is closed; one line at most.

**§4 quotes.** McCormack, Tirtha, Santagati, Valauskas and the HN comments match their sources, each attached to what it was said of. Small fixes:
- The HN commenters are pseudonymous (sethkim, nyc_pizzadev), not anonymous. The "4th pillar" would be added to Rattle's three stated goals. A reply (cyanmagenta: "I draw the opposite conclusion") argues that optimised compiler output already fails a "human understanding" pillar, and "it doesn't matter anymore". It is a usable counter-voice. The points now stand at 665, so give the figure with a date.
- Tirtha's footer gives his full name, Tirtha Sarker. His report puts Musk's first quote under "by the end of 2026": that is Tirtha's framing, outside the quote marks. His "plausible continuations of token sequences" uses "continuation" dismissively. If a page quotes it, watch link direction against the glossary's *Continuation*.
- Santagati's line closes a three-level scheme ("Level 3: AI writes binaries directly. The Musk claim."), and he adds "The real shift isn't about binaries or assembly or low-level code". The "middle position" reading fits. The post now resolves at es617.dev.
- McCormack's skill is at github.com/drewmccormack/llmc (named in the post).

**Other spot checks** hold: STOKE, Neri, LLM-Vectorizer, the two Meta LLVM papers, LLM4Decompile, the multi-agent decompilation paper, SCRIBE, Guess & Sketch, CRT, Guaranteed Guess, IntOpt, No More Translation, MLGO (paper and docs), BOLT, AIxCC, Carlini. Two refinements:
- LLM-Vectorizer turns scalar programs into vectorised code and checks it with Alive2 on LLVM IR. It does not edit compiled code.
- LLM-VeriOpt is now [C] from the paper (samainsworth.github.io PDF). It is a Qwen-3B peephole optimiser over LLVM IR, trained with GRPO using "semantic-equivalence signals from the Alive2 formal verification tool as part of the reward function", and it "produces verifiably correct output 90% of the time". Open check 5 is closed.

**Readings stated as fact**
- §1: "They change layout, not meaning, which is why they are trusted." No source gives the "which is why", and BOLT does more than layout [U, memory]. Mark the whole sentence as a reading, or cut "which is why".
- Placement option 3: "models working near the bottom line only when a higher level, source or contract, says what correct means". The Chacón Sartori study below has models edit executables with no source and no listing; hidden tests and a change request set what is correct. Reword: only when something outside the binary (source, contract or tests) says what correct means.

**Missed work (2025–2026), checked at abstract level**
- **Chacón Sartori, "Do Language Models Still Need the Compiler? Direct Editing of Executables and the Decoding Bottleneck"** (arXiv 2611.35246; v1 25 November, v2 12 December 2026) [C, abs]. This is the closest match to the brief's "AI directly modifying binaries".
  - Set-up: six models receive an AArch64 executable of about 1.5 KB, "written as bits", and a change request, "and answer once with edits on the bits; hidden tests run the edited file".
  - Results: "Claude Opus 5.5 solves 94 of the 100 tasks with neither source information nor the listing". A disassembler listing takes DeepSeek-V4.1-Flash "from 48 to 98 percent". "With the source file and the compiler, five models solve 95 to 100 percent." With tools, Claude Opus 5.5 "solves about six in ten runs on 17 real changes to Toybox".
  - It belongs in (d), and it changes three things. Headline 1: direct edits to binaries are now studied, not only decompile, patch and recompile. Headline 3: SuperCoder's "cannot replace compilers" is about generating code from C, not about editing a binary. §4: the paper's title asks the note's question, and its answer is that it depends on the model.
- **AsmEvo** (AMD and others, arXiv 2608.20711, August 2026) [C, abs]. An agent edits "an already compiled AMDGPU code object, where the deployed binary is the only behavioral oracle", and accepts candidates "only after differential verification". Results: 1.35× geometric mean, with 29 of 30 KernelBench kernels improved, and gains on "MI300X production workloads". This is kind (a) on GPU binaries. The discard line "GPU-kernel optimisation by LLMs (CUDA): source-level" does not cover it.
- **sail-x86** (Rui Ueyama and Takahiro Shinagawa, arXiv 2611.40606, November 2026) [C, abs]. An LLM proposes shorter rewrites of 5,446 straight-line blocks of handwritten assembly, and the formal x86-64 specification "proves 714 of the proposals equivalent to the originals and refutes 41 with concrete counterexamples". It belongs in §3: a model's proposal with a formal check at machine-code level. The specification itself was built with LLM-assisted translation.
- **LPO** (ASPLOS 2026, arXiv 2508.16125) [C, abs]. A loop of LLM and verifier finds missed LLVM peephole optimisations, "up to 22 out of 25" previously reported ones. This is kind (b): the results go into the compiler.
- **Seen but not read beyond the abstract:** "Recompilation Is Not Enough" (2609.07201; repair of decompiled C, gated by tests, on Coreutils) and CyberBinGym (2611.10723; agents turn binary patches into exploits, the security flip side). Title only: "SoK: Are LLMs Reliable at Source Code Recovery?" (2610.10858) [U]. Search summary only: a Stanford dissertation by Anjiang Wei (March 2026) [U, search].

**Placement and discard.** Placement option 1 takes the corrected `asm fn` wording above. In the discard list, drop the blanket GPU line (AsmEvo works on binaries). The rest stands.

**Not re-opened this round:** the DARPA AMP page, the Propeller page, the Alive2 README, S10, and Musk at the primary (Reuters). No host refused access; aicyberchallenge.com was not retried.
