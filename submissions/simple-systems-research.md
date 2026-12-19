# Simple systems for studying the stack — research note

Research round, 2026-12-19, for the capture `submissions/language-games-across-the-stack.md`, § 1, Jules's scope [A]: "simple systems, e.g. a z80 processor where there are already higher level languages, reduced binary instruction set". The question: on which small machine does the whole stack, from higher-level languages down to bytes, stay small enough to study concepts and their translation between layers, with behaviour checkable exactly? Planned uses (from the brief): (a) parallel implementations of the same tasks at several levels; (b) formal concepts and enriched categories built from code statistics at each level, checked against semantics; (c) small models working at the lower levels (`plan/small-model-experiments/machine-language-experiment.md`). Options only; nothing is decided here.

**Marks.**
- **[C]** checked against a source opened in this round, named by its key in the source list (S numbers).
- **[U]** unverified. "[U, search]" = a search summary said so, the source was not opened; "[U, memory]" = not even that.
- **Reading:** my own inference from checked material. No source claims it.

**What the site already holds** (checked 2026-12-19). No page or post names the Z80, the 6502, RISC-V, CHIP-8, SUBLEQ, Forth machines or Nand2Tetris. The working notes do: `submissions/ai-binary-modification-research.md` has the RISC-V binary-level proofs (Anthropic with Theorem) and assembly translation into RISC-V; `submissions/language-games-across-the-stack-research.md` has interpretability on assembly (none found). Not repeated here. Collision: `jonas` is Hans Jonas; Eric Jonas (below) would collide. Tierra (Tom Ray) is on *Complex adaptive systems*, Applications, "Artificial life"; that meets the Computational Life paper below.

---

## Headlines

1. **Three real machines, three different kinds of simple.** The 6502 is the smallest real set: 56 instructions in 151 opcodes, one byte of opcode [C, S9]. RV32I is the most regular: 40 instructions, four formats, all 32 bits long [C, S12]. The Z80 has the richest culture of languages above it but the largest set: 252 one-byte instructions plus 308 behind four prefix bytes [C, S1].
2. **8-bit machines allow exact checking by exhaustion; RV32I has a formal specification instead.** A 6502 superoptimiser checks a candidate against "at most 256 tests" because inputs are 8-bit [C, S19]. RV32I inputs are 32-bit, too many to try; its Sail model is the official formal specification, executable and exported to Isabelle, Rocq and Lean [C, S13]. For the Z80 and 6502 no model in a proof assistant was found; the Z80 has a B-method model of its 158 documented instructions [C, S4].
3. **Instruction-level test data exists for the Z80 and 6502 in bulk, as JSON.** Z80: 1,604 files of 1,000 tests each, with full state before and after and the bus cycles [C, S5]. 6502: one file per opcode, 10,000 tests each [C, S6]. These are ground truth for a learned emulator or a model's predictions. RISC-V has assembly test suites instead (riscv-tests, the architectural tests) [C, S14, S15].
4. **One C compiler, two 8-bit targets.** SDCC compiles standard C to both the Z80 and the MOS 6502 [C, S16]. BBC BASIC exists for the Z80 (open source, Zlib) [C, S17] and began on the 6502 [U, memory]. Reading: the same high-level program can be lowered into two different bottom-line games, which is the "comparing two concrete categories" set-up of the capture.
5. **Two kinds of crossing between levels.** Compilers translate (C to assembly to bytes). Interpreters do not: a BASIC or Forth program stays data that an interpreter in machine code reads. The 8-bit culture has both in quantity (BASIC, Forth, p-code). Reading: this gives the capture's § 3 a second mode beside translation, testable on the same machine.
6. **Prior machine-learning work on these machines is thin and mostly informal, with three solid exceptions.** Jonas and Kording (2017) used the 6502 as a "model organism" and found that neuroscience methods "do not meaningfully describe the hierarchy of information processing" in it [C, S22]. Agüera y Arcas and others (2024) found self-replicators arising from random 16-byte programs on a Z80 emulator, and none in SUBLEQ [C, S23]. Two 2026 hobby projects compiled a 6502 and a RISC-V CPU into a language model's weights, untrained, exact on their tests [C, S24]. No peer-reviewed work on models writing, translating or decompiling Z80 or 6502 code was found [U, search].
7. **Corpora are small and uneven.** Rosetta Code (GFDL 1.3) has about 127 tasks in Z80 assembly, 129 in 6502, 56 in RISC-V [C, S18]; nearly all also have a C solution. Archived home-computer software is large but mostly under copyright [U, memory]; one 6502 tool author found no "good corpus of permissively licensed binaries for the 6502" [C, S20]. Reading: for parallel corpora, compiling one's own programs at several levels gives more and cleaner data than collecting.

---

## 1. Instruction sets

**Z80.**
- Size: "a language of 252 root instructions and with the reserved 4 bytes as prefixes, acceses an additional 308 instructions"; it "contains the 78 - 8080 opcodes as a subset" [C, S1]. The B model counts 158 instruction types ("It supports 158 different instructions and all of them were specified") [C, S4].
- Encoding: the four prefixes are CB, ED, DD and FD; an instruction can have up to four parts and four bytes [C, S3]. ED "encompasses only 60 of 256 available opcodes" [C, S3].
- Undocumented behaviour: IX and IY can be used as 8-bit halves [C, S3]; flag bits 3 and 5 are undocumented and checked only by ZEXALL, not ZEXDOC [C, S7]; an internal register (WZ) and two hidden state bits (Q, P) affect flags and must be modelled to pass the JSON tests [C, S5]. Sean Young's 1998 notes run to prefixes, flags, interrupts and the R register [C, S2].
- Registers and memory: an accumulator and six 8-bit registers pairable into three 16-bit ones, stack pointer, program counter, two index registers [C, S1]; a duplicate register set [C, S3]; 64 KB memory and a separate I/O space [C, S3].
- Complete description: possible but long. Reading: the documented core is a page or two of tables; the full chip, with flags 3 and 5, WZ and timing, is what emulator authors spent decades pinning down.

**6502.**
- Size: 56 instructions in 151 of the 256 opcodes; the other 105 are undefined and do "strange and occasionally hard-to-predict" things [C, S9].
- Encoding: opcodes have "the general form AAABBBCC, where AAA and CC define the opcode, and BBB defines the addressing mode"; instructions are one to three bytes [C, S9]. Addressing modes: implied, absolute, indexed absolute, zero page and indexed zero page, relative, accumulator, (indirect,X), (indirect,Y), immediate [C, S9].
- Registers and memory: few registers (accumulator, X, Y, stack pointer, status [U, memory]); code "uses the zero page much as code for other processors would use registers"; the stack is fixed at page 1 [C, S9]. A decimal (BCD) arithmetic mode has its own test program [C, S10].
- Complete description: the documented set fits on one page [U, memory]. Reading: the most compact real set here, but addressing modes and the zero page make it irregular in another way: much of the "register" work happens in memory.

**RV32I.**
- Size: "RV32I contains 40 unique instructions", 38 for a minimal implementation [C, S12].
- Encoding: "four core instruction formats (R/I/S/U)… All are a fixed 32 bits in length" [C, S12]. Immediates are split across fields in some formats [U, memory].
- Registers and memory: 32 registers of 32 bits, "Register x0 is hardwired with all bits equal to 0", plus the program counter [C, S12]. RV32E has 16 registers [C, S12]. Multiplication and division are a separate extension (M) [C, S12, contents]; a C compiler targeting plain RV32I calls library routines for them [U, memory].
- Complete description: the specification itself is formal (Sail) [C, S13]. Reading: the easiest real set to describe completely and regularly; the cost is 32-bit words, which make "behaviour checkable exactly" a matter of proof or sampling, not of trying all inputs.

**An invented toy machine.** The plan's choice: about a dozen instructions, an interpreter "in a few hundred lines of Python", fully under control [C, plan note]. Ready-made versions exist:
- Nand2Tetris's Hack computer: 16-bit, "only two types of instructions", 18 ALU computations, no hardware multiply or call [C, S26]; the course builds an assembler, a VM, a "Java-like programming language" (Jack) and an OS on it [C, S26]. Materials "free and open-source, as long as you operate in a non-profit setting" [C, S27].
- CHIP-8: an interpreted language of the 1970s; 35 opcodes, all two bytes [C, S26]. Later interpreters "subtly changed the semantics of a few of the opcodes", so many programs run differently on different interpreters [C, S26]. Reading: same bytes, different meaning by host; a ready case for the capture.
- SUBLEQ: one instruction; an operating system with a "C-like compiler" has been built on an emulated SUBLEQ machine [C, S26].
- Uxn: a stack machine with "32 standard opcodes and 8 immediate opcodes" [C, S28]; five bits of opcode and three of mode [U, search]. Reading: if so, every byte is a valid instruction.
- LC-3: a teaching machine, 16-bit instructions, 15 opcodes used [C, S26].

**Other real candidates.** The 8080: the Z80's 8080 subset has no prefixes [C, S1]; the Python Z80 package also emulates the 8080 and passes the 8080 exercisers [C, S8]. AVR: 8-bit, about 130 instructions [U, memory], designed with compiler writers for "efficient compilation of high-level languages" [C, S26]; avr-gcc [U, memory]. Not pursued further.

## 2. Languages above each machine

- **Z80.** C: SDCC (C89 to C23) [C, S16]; z88dk, "c compiler, assembler, linker, libraries" for "over a hundred z80 family machines" [C, S17]. BASIC: BBC BASIC (Z80) v5, Zlib, whose generic interpreter "(just!) fits in 16 Kbytes" [C, S17]; Sinclair, MSX and Microsoft BASICs in ROMs [U, memory]. Pascal (Turbo Pascal under CP/M), Forth (CamelForth), PL/M via the 8080 [U, memory].
- **6502.** C: cc65 (Zlib) [C, S17]; llvm-mos, an LLVM fork for the 65xx [C, S17]; SDCC [C, S16]. BASIC: Microsoft BASIC 1.1 for the 6502, source released under MIT, with builds for the Apple II, PET, OSI and KIM-1 [C, S17]; BBC BASIC, Applesoft, Commodore BASIC [U, memory]. Pascal (UCSD p-System, Apple Pascal), Forth (fig-FORTH), PLASMA (a bytecode language) [U, memory].
- **RV32I.** Everything: GCC, LLVM, Rust, MicroPython and more [U, memory]. A bare-metal GCC cross-compiler is packaged in Ubuntu 24.04 (gcc-riscv64-unknown-elf 13.2) [C, S30].
- **Toy machine.** Only what is built. Hack comes with Jack, the VM and the assembler [C, S26].

**Levels.** Reading, from the above:
- Z80 and 6502: BASIC (interpreted) / C / assembly / bytes, four levels, each with real code. On the 6502, llvm-mos adds LLVM IR as a named intermediate language; SDCC's intermediate form is internal [U, memory].
- RV32I: C / LLVM IR or GCC's internal forms / assembly / bytes; many more source languages, but each one large.
- Hack: Jack / VM code / assembly / bytes, designed as a clean ladder, all small.
- The same program at each level: possible on all four. Compiling gives it for free from C down; BASIC and assembly versions have to be written (or taken from Rosetta Code, § 4).

## 3. Checking meaning

- **Z80.** ZEXDOC and ZEXALL (Frank Cringle): exercisers for a real Z80 or an emulator, under CP/M, GPL v2 [C, S7]; they compare a CRC of machine states with values taken from a real chip [U, search]. SingleStepTests: per-instruction JSON, MIT [C, S5]. Python: the `z80` package (MIT), C++ with a Python API, "accurate machine cycle-level emulation", "Supports undocumented instructions, flags and registers", passes zexall and the 8080 tests [C, S8]. Formal: the B model (Medeiros Jr and Déharbe, 2009), all 158 instructions, "all of the 2926 proof obligations were proved"; it leaves out timing [C, S4]. No model in Isabelle, Rocq, Lean or HOL was found [U, search].
- **6502.** Klaus Dormann's functional test "to test all valid opcodes and addressing modes", plus decimal and interrupt tests, GPL-3.0 [C, S10]. SingleStepTests (MIT), also for 65C02 variants and the NES's 6502 [C, S6]. Python: py65 (BSD), built for "ease of use and modularity rather than performance" [C, S11]. Below the bytes: the chip is understood "at all levels, from the overall logical flow, via logical gates, to the dynamics of transistors" [C, S22]; the transistor-level simulation is Visual6502 [U, memory]. Formal: equivalence of short sequences checked with a theorem prover in a peephole superoptimiser [C, S20]; no proof-assistant model found [U, search].
- **RV32I.** Sail: "the instruction semantics" with encoders and decoders, an executable emulator, theorem-prover definitions "in Isabelle, Rocq, and Lean", and "proof about binary code (in Islaris)" [C, S13]. Tests: riscv-tests; the architectural certification tests (Apache-2.0) [C, S15]. Python: tinyrv, "less than 1000 lines of python", validated "using riscof and riscv-tests" [C, S14]; riscemu (MIT) [C, S14]. QEMU user mode packaged [C, S30].
- **Toy machine.** Exact by construction: the interpreter is the definition. Reading: nothing external checks it, and nothing needs to; the question is only whether its semantics is rich enough to be interesting.
- **Exhaustion.** Reading, from S19: on an 8-bit machine, a function of one byte is checked completely with 256 runs, of two bytes with 65,536. That is "behaviour checkable exactly" without proofs. On RV32I the same needs a solver or a proof against Sail.

## 4. Corpora

- **Rosetta Code** [C, S18; counts are category members, API, 2026-12-19; licence "GNU Free Document License 1.3" per the site's own record]:
  - Z80 assembly 127 tasks; of these 121 also in C, 87 in BBC BASIC, 102 in Forth, 96 in Pascal. ZX Spectrum BASIC 219 tasks, 45 shared with Z80 assembly and C.
  - 6502 assembly 129; 119 also in C, 91 in BBC BASIC, 101 in Forth. Commodore or Applesoft BASIC with 6502 and C: 79.
  - RISC-V assembly 56; all 56 also in C.
  - 8080 assembly 125. Z80 and 6502 share 79 tasks; all three assemblies share 14.
  - Caution, Reading: the assembly entries are written by hand for particular machines (a Spectrum, a NES), not compiled from the C entries. They are parallel by task, not by translation.
- **Other code.** No Z80- or 6502-specific dataset on Hugging Face was found; general code sets hold some Z80 files under their original licences [U, search]. A hobby Z80 model was trained on "a corpus of scraped Z80 source code" [C, S25]. Open-licensed source of note: Microsoft BASIC 6502 (MIT) and BBC BASIC Z80 (Zlib) [C, S17]. Home-computer archives (Spectrum, C64, CP/M) are large; most of the software is under copyright [U, memory].
- **Making a corpus.** Reading: SDCC, cc65 and GCC are packaged [C, S30]; compiling a few hundred small C programs at several optimisation levels, for two or three targets, gives aligned source–assembly–byte triples with known behaviour, which neither Rosetta Code nor the archives provide.

## 5. Prior machine-learning work

- **Z80.**
  - Agüera y Arcas, Alakuijala, Evans, Laurie, Mordvintsev, Niklasson, Randazzo and Versari, "Computational Life" (arXiv 2406.19108, 2024) [C, S23]. A 2D grid of 16-byte programs "initialized with uniform random noise", pairs run for 256 steps on a Z80 emulator: "a number of self-replicator generations exploiting different Z80 features emerging". First stack-based copiers, then ones that "exploit 'LDIR' or 'LDDR' instructions". On the 8080, replicators "seem to always be two bytes repeated". In SUBLEQ "we do not observe this transition from pre-life to life". Reading: the nearest published neighbour of the machine-language experiment (a bare instruction set, no human code, structure arising), though by selection, not by a model learning. Critics call the "pre-life to life" framing overstated [U, search].
  - A. C. Jokela, "Teaching a Transformer to Write Z80 Assembly" (tinycomputers.io, 3 June 2026), a blog [C, S25]: a 228-million-parameter transformer; reinforcement learning with an emulator as reward "never exceeded single-digit accuracy"; supervised learning on generated data reached "one hundred percent on a sixteen-task benchmark". Self-reported, small.
  - z80-optimizer (2026): a GPU brute-force superoptimiser claiming "provably optimal" replacements, self-reported [C, S21]. Not machine learning.
  - Frontier models writing Z80 code with help (Hackaday, April 2026) [U, search].
- **6502.**
  - Eric Jonas and Konrad Kording, "Could a Neuroscientist Understand a Microprocessor?" (*PLoS Computational Biology*, 2017) [C, S22]: "the approaches reveal interesting structure in the data but do not meaningfully describe the hierarchy of information processing in the microprocessor"; they argue for "using complex non-linear dynamical systems with known ground truth, such as the microprocessor as a validation platform". Reading: directly relevant to use (b), checking concept structure found from data against a known semantics, and to the interpretability gap the parallel note records.
  - Superoptimisers: DeiMOS, exhaustive, programs "up to ~11 bytes" [C, S19]; 6502-enumerator, a peephole superoptimiser after Bansal and Aiken (ASPLOS 2006) [C, S20].
  - nesformer (October 2026): the NES's 6502, RAM and a game ROM compiled into a stock Qwen3.5 model; "Nobody trained these weights; a compiler computed every one" [C, S24]. Not learning; an exact machine expressed in a transformer.
  - A small transformer trained on py65 traces to predict register states [U, search; the Codeberg repository did not resolve].
  - The Atari 2600's 6507 sits under the Arcade Learning Environment, a standard reinforcement-learning benchmark; the agents learn from screens, not code [U, memory].
- **RISC-V.**
  - Qwenputer (October 2026): "a 32-bit RISC-V CPU compiled and inserted directly into" Qwen3.5-4B's weights, none learned; it "passes the official riscv-tests suites" [C, S24]. It began with CHIP-8 [C, S24].
  - LLMs as end-to-end compilers (arXiv 2511.04132): of x86, ARM and RISC-V, "RISC-V achieved the highest average number of executable samples" [C, S29].
  - Model-made transpilation into RISC-V and binary proofs on RISC-V: see `submissions/ai-binary-modification-research.md`.
- **Decompilation of 8-bit code by models; LLM benchmarks on retro assembly:** none found [U, search]. Ghidra disassembles both 8-bit sets [U, memory].
- **Toy machines:** the library-learning and program-synthesis line in the plan note's prior-work list, still to be researched there.

## 6. Effort on one laptop with Python

Reading, from the checked parts:
- **Z80.** `pip install z80` [C, S8]; SDCC from Ubuntu (4.2.0) [C, S30]; z88dk not packaged there, built from source [U]. Tests load as JSON. Extra cost: deciding how much undocumented behaviour counts; ZEXDOC-level (documented flags) is a defensible line [C for the split, S7].
- **6502.** `pip install py65` [C, S11]; cc65 from Ubuntu (2.19) [C, S30]; llvm-mos from its SDK [U]. Ubuntu's SDCC 4.2.0 may predate its 6502 back end [U, memory]. Smallest documented set; exhaustive checking cheap.
- **RV32I.** Cross-compiler and QEMU from Ubuntu [C, S30]; `pip install tinyrv` [C, S14]; Sail emulator from binary releases [C, S13]. Easy tools, large toolchains; tokenising 32-bit words needs a decision (bytes, fields or assembly text).
- **Toy machine.** A few hundred lines, but every level above (assembler, compiler, interpreter) must be built and is the researcher's own design. Hack saves that work under a non-profit licence [C, S27].

---

## Comparison

| | Z80 | 6502 | RV32I | Toy (own; or Hack) |
|---|---|---|---|---|
| Instructions | 158 types; 252 + 308 opcodes | 56; 151 opcodes | 40 | ~12 (own); Hack 2 types, 18 ALU ops |
| Encoding | 1–4 bytes, 4 prefixes | 1–3 bytes, AAABBBCC | fixed 32-bit, 4 formats | as designed; Hack 16-bit |
| Registers / memory | 7 + pairs, index, alternate set; 64 KB + I/O | A, X, Y; zero page as registers; 64 KB | 32 × 32-bit, x0 = 0 | as designed |
| Undocumented behaviour | yes, substantial | 105 undefined opcodes | none (spec is formal) | none |
| Compilers | SDCC, z88dk | cc65, llvm-mos, SDCC | GCC, LLVM, all | Jack (Hack) |
| Interpreted levels | BASIC, Forth | BASIC, Forth, p-code | possible, little used | Hack VM |
| Instruction tests | ZEXALL; JSON 1,604 × 1,000 | Dormann; JSON 10,000 per opcode | riscv-tests, arch tests | own |
| Formal model | B (2009) | none found | Sail → Isabelle, Rocq, Lean | own |
| Exhaustive input check | 8-bit: yes | 8-bit: yes | 32-bit: no | as designed |
| Python emulator | `z80` (MIT) | py65 (BSD) | tinyrv, riscemu | trivial |
| Rosetta Code tasks | 127 | 129 | 56 | ~2 (Jack) |
| Prior ML | self-replicators; hobby model | Jonas–Kording; compiled into weights | compiled into weights; LLM compilers | library learning (plan) |

All cells from §§ 1–5 with their marks there.

## How each fits the purpose (trade-offs, no verdict)

- **Z80.** For: Jules's own example; the richest stack of real languages; one C compiler shared with the 6502; the one real machine with a published emergence result (Computational Life). Against: the largest set; prefixes make the byte-level game irregular, so token statistics at the bottom will mix encoding artefacts with concepts; undocumented behaviour must be fenced off. A middle way, Reading: the 8080 subset (no prefixes) with the Z80's culture above it.
- **6502.** For: the smallest real set; exact exhaustive checking; the best-studied chip below the bytes, down to transistors, and the Jonas–Kording precedent for testing analysis methods against ground truth (use b). Against: addressing modes and the zero page spread one concept (a variable) over many byte forms; fewer registers make compiled C long and odd.
- **RV32I.** For: regular, formally specified, with proofs reachable in Lean; the field's own current target (binary proofs, model transpilers); the cleanest byte-level game for statistics. Against: 32-bit values end exhaustive checking; the languages above are large and modern, against Jules's "not very complex systems"; Rosetta Code coverage is half the 8-bit ones.
- **Toy machine.** For: full control, the plan's original choice for use (c), and the only option where the bottom line can be "too poor or too rich" by design. Against: no languages above it unless built, so no culture and no natural corpus; findings may not transfer. Hack is a middle way with a ready ladder.
- **Combinations**, Reading: a toy machine for the emergence experiment (c) and one real 8-bit machine for the stack studies (a, b); or the same C programs through SDCC to both the Z80 and the 6502, two lower games from one higher, for comparing their concept structures.

---

## Open checks

1. Zilog's Z80 CPU User Manual (UM0080) for the instruction count and the official register list; the PDF link returned HTML.
2. The 6502's register list and the documented instruction table from a primary data sheet (only Wikipedia was read).
3. Which SDCC version first supports the MOS 6502 (Ubuntu ships 4.2.0).
4. ZEXALL's reference chip and CRC method from the source (search summary only).
5. Whether any proof-assistant model of the Z80 or 6502 exists (two searches found none).
6. The Codeberg 6502 transformer project; the Hackaday Z80 article.
7. Rosetta Code counts: category membership undercounts entries that lack the category tag; a page scan would firm them up.
8. Critiques of Computational Life: open the critical review before a page uses it.
9. The plan note's prior-work list (DreamCoder line, STaR, Stitch) remains [U] there.

## Sources opened

- **S1** Zilog, "Z80 CPU Introduction" (1995), z80.info/z80brief.htm.
- **S2** Sean Young, "Z80 Undocumented Features (in software behaviour)", v0.3, October 1998, z80.info/z80undoc3.txt (contents).
- **S3** English Wikipedia, "Z80 instruction set" and "Zilog Z80", wikitext, 2026-12-19.
- **S4** Valério Medeiros Jr and David Déharbe, "Formal Modelling of a Microcontroller Instruction Set in B", SBMF 2009 (doi 10.1007/978-3-642-10452-7_19), PDF at atelierb.eu.
- **S5** SingleStepTests/z80: README.MD, repository tree (1,604 files in v1/), GitHub API.
- **S6** SingleStepTests/65x02: README.md and 6502/README.md.
- **S7** agn453/ZEXALL README.
- **S8** kosarev/z80 README; PyPI `z80` 1.2.0.
- **S9** English Wikipedia, "MOS Technology 6502", wikitext.
- **S10** Klaus2m5/6502_65C02_functional_tests README.
- **S11** mnaberez/py65 README; PyPI `py65` 1.2.0.
- **S12** RISC-V ISA manual, unprivileged, release 2026-12-18 (riscv-spec.html), § 2.1 and contents.
- **S13** riscv/sail-riscv README.
- **S14** PyPI: tinyrv (description), riscemu, tinyfive.
- **S15** GitHub metadata: riscv-software-src/riscv-tests, riscv-non-isa/riscv-arch-test.
- **S16** SDCC home page, sdcc.sourceforge.net.
- **S17** GitHub: z88dk and cc65 metadata; llvm-mos README; rtrussell/BBCZ80 README; microsoft/BASIC-M6502 README.
- **S18** Rosetta Code MediaWiki API: category members and overlaps, site rights info, 2026-12-19.
- **S19** DeiMOS article (aransentin.github.io/deimos) and README.
- **S20** RussellSprouts/6502-enumerator README.
- **S21** oisee/z80-optimizer README.
- **S22** Jonas and Kording, *PLoS Comput Biol* 2017, doi 10.1371/journal.pcbi.1005268, abstract via Europe PMC.
- **S23** Agüera y Arcas et al., arXiv 2406.19108v2, abstract and full text (Introduction; "Real-world instruction sets"; SUBLEQ).
- **S24** dbreunig/nesformer README; divagr18/qwenputer README and metadata.
- **S25** A. C. Jokela, tinycomputers.io, 3 June 2026 (via the site's feed).
- **S26** English Wikipedia: "CHIP-8", "Hack computer", "One-instruction set computer", "Little Computer 3", "AVR microcontrollers", wikitext.
- **S27** nand2tetris.org home page.
- **S28** XXIIVV, "uxntal opcodes" (oscean repository).
- **S29** arXiv 2511.04132, abstract and cross-platform section.
- **S30** apt-cache on Ubuntu 24.04, 2026-12-19 (sdcc, cc65, gcc-riscv64-unknown-elf, qemu-user).

## Blocked or not opened

- zilog.com UM0080 and the myquest.nl copy of Young's v0.91 returned HTML, not PDFs.
- Codeberg nickolaev/6502: not found via the API.
- Not opened: the Hackaday article, the Computational Life critiques, Visual6502, the Nand2Tetris book, Bansal and Aiken 2006, the ALE papers.

## Placement options (options, not decisions)

1. **The machine-language experiment** (`plan/small-model-experiments/machine-language-experiment.md`): its "bottom line" choice can cite this comparison; Computational Life is prior work for its question and is missing from its list; the JSON test suites are ready data for its base model if a real machine is chosen.
2. **The capture** (`submissions/language-games-across-the-stack.md`): § 1's candidate line [S] can be replaced by Headlines 1–4; § 3 can take Headline 5 (interpretation as a second crossing) and the CHIP-8 case (same bytes, different meaning by host).
3. ***Complex adaptive systems*, Applications, "Artificial life"**: one sentence on Computational Life beside Tierra, with its critics, if Jules wants the 2024 result there. Backing: the arXiv paper.
4. **No site page proposed.** The machines are working tools for an experiment, not subjects SPLectrum leans on.
5. **Person pages: none proposed.** Eric Jonas (collision with `jonas`, Hans Jonas), Kording and Agüera y Arcas are cited for one paper each.

## Discard list

- Cycle timings, bus states and interrupt modes beyond their role in the tests.
- The 65C02, 65816, Z180, eZ80 and other successors.
- z80-optimizer's daily logs, GPU details and image generators.
- Qwenputer's arithmetic benchmarks and add-on models; nesformer's games and set-up.
- The history of the chips, their designers and the home computers.
- LC-3 and AVR beyond one line each.

## Cold check (2026-12-19)

A second researcher re-opened the sources. Most [C] facts hold: the 6502 counts (56, 151, 105), the RV32I count, formats and x0, the Zilog 252 + 308, the B paper's 158 and 2926, the JSON suite sizes (1,604 × 1,000; 10,000 per opcode), every licence named, every Rosetta Code count and overlap (re-run through the API: 127, 129, 56, 125, 219; 121, 119, 56, 79, 14; 87/91 BBC BASIC, 102/101 Forth), and the quotes from Jonas–Kording, Computational Life, Qwenputer, nesformer and arXiv 2511.04132. The following corrections apply over the note.

**Corrections**
- **158 is Zilog's own count, not only the B model's.** S1 itself ends "No. of Instructions: 158 (78 instructions of 8088 are a subset)" ("8088" is the transcription's slip for 8080). Wikipedia cites the same Zilog page for "158 different 'instruction types', 78 of which are the same as those of the Intel 8080"; "instruction types" is Wikipedia's wording. The B paper says "It supports 158 different instructions and all of them were specified". Headline 1 and the table: give 158 as Zilog's count of instructions, with 252 + 308 as the opcode count from the same page. S1 is a z80.info transcription marked "Copyright (c) 1995 Zilog", with typos ("acceses" is as found).
- **The JSON suites are emulator output, not silicon.** Z80 (S5): "These tests were created by translating Ares' Z80 core, then fixing up some bugs … But they're probably not perfect." 65x02 (S6): produced by "an implementation that conforms to all available documentation, official and third-party; passes all other published test sets; and has been verified by usage in an emulated machine." Headline 3's "ground truth" is too strong: write "reference data from a well-tested emulator". ZEXALL is the hardware-anchored one: its source header (1994) says the CRC "is compared to an expected value that was found empirically on a real Z80" [C, agn453/ZEXALL zexall.z80]; this closes Open check 4. The 6502 suite has 256 files, so it covers the 105 undefined opcodes too [C, repository tree].
- **WZ, Q, P.** The README says what each tracks (WZ "an internal register to the Z80"; Q "to track if flags were modified for X/Y flag behavior in 2 instructions"; P "if 'ld a,i' or 'ld a,r' were executed last"). That they "must be modelled to pass" is a Reading, since the final states compare them. "MEMPTR", the community name for WZ, does not appear in the sources opened [U, memory].
- **DeiMOS quote.** The source says "we commonly only have to run at most 256 tests"; the note drops "commonly". The 256 holds for functions of one byte.
- **RV32I formats.** Besides the "four core instruction formats (R/I/S/U)" there are "a further two variants of the instruction formats (B/J) based on the handling of immediates" (S12, § 2.1.3). The split immediates were marked [U, memory] and can be [C, S12 § 2.1.3]. Table: "4 core formats + 2 immediate variants".
- **RV32I does have unspecified behaviour.** S12 says "The behavior upon decoding a reserved instruction is UNSPECIFIED", and § 1.7 defines UNSPECIFIED behaviours and values. The table's "none (spec is formal)" is an overclaim. Better: "no undocumented behaviour; some behaviour deliberately UNSPECIFIED".
- **Sail is not "the specification itself".** The ratified specification is the prose manual. The Sail README says the model "has been adopted by RISC-V International"; "official" is not its word. § 1's "the specification itself is formal (Sail)" should read "a formal model adopted alongside the prose specification". The prover export is a capability of the Sail tool ("At present it supports Isabelle, Rocq, and Lean"), and the README calls its Lean emulator "experimental".
- **SDCC's 6502 port dates from 4.2.0.** SDCC 4.2.0 (8 March 2022) lists a "New in-development mos6502 port". 4.3.0 (dated 7 June 2023 on the site) excludes mos6502 from struct/union parameters and returns. 4.4.0 (29 January 2024) adds "struct / union parameters for hc08, s08 and mos6502" and lists the WDC 65C02. The current release is 4.6.0 (22 June 2026) [C, sdcc.sourceforge.net and previous.php]. So Ubuntu's 4.2.0 does not predate the back end, as the note's [U, memory] said; it carries the early in-development version. Whether Debian's build enables that port is [U]. A practical line: an upstream SDCC of 4.4 or later.
- **Licences to add.** z88dk is under the Clarified Artistic License [C, its LICENSE]; the note names no licence for it. BBC BASIC (Z80): licence.txt is zlib, © 2024 R. T. Russell, and the README adds that "the name 'BBC BASIC' … is not transferrable to a derived or forked work". **Rosetta Code:** the footer and API say "GNU Free Document License 1.3", but the site's Copyrights page says contributions are released "under the GNU Free Documentation License, version 1.2". The same page warns that the material "is not compatible with most software licenses, including OSI-approved licenses such as the GPL". Record both versions and the warning before any use of the corpus beyond study.
- **BBC BASIC began on the 6502.** This can move from [U, memory] to [C, Wikipedia "BBC BASIC"]: "originally supplied on an installed ROM for the BBC Microcomputer which used a 6502 microprocessor". Reading: BBC BASIC (Z80) v5 is a later implementation, "largely compatible with Acorn's ARM BASIC V" (S17), so it is not the same dialect version as the BBC Micro's.
- **6502 registers.** The [U, memory] list is in S9 (A, X, Y, S, P with seven flags, 16-bit PC) and can be [C, S9]. AAABBBCC is Wikipedia's account, which itself adds "This pattern is not universal, as there are exceptions".
- **Jonas and Kording.** The quotes match the abstract. The abstract says only "a classical microprocessor", so the 6502 identification needs the full text, opened now (PLOS HTML): "we use an engineered system, the MOS6502", working from the Visual6502 team's reconstruction ("reverse-engineered the 6507 from physical integrated circuits"). Visual6502 can move from [U, memory] to [C, PLOS full text]. Reading: the study analyses a transistor-level simulation running games, with neuroscience analysis methods. It is not machine learning and not about code. Headline 6 and § 5 should say "prior work using these machines as test beds", not "machine-learning work".
- **Computational Life, SUBLEQ.** The paper: "a counterexample of a language where, despite significant effort, we did not observe self-replicators: SUBLEQ". The authors also tried a variant, RSUBLEQ4. Their smallest hand-written self-replicators are 60 bytes (SUBLEQ) and 25 bytes (RSUBLEQ4). Seeded soups behave differently: "if we seeded the soup with one self-replicator, self-replicators would quickly and often take over the entire soup". Random soups "remained in almost complete random uniformity even following billions of executions". Their explanation is a hypothesis: replicator length plays "a critical role … but we expect it to not be the sole factor". Headline 6's "none in SUBLEQ" should read "not observed in SUBLEQ or a variant, although seeded replicators spread". The Z80 runs also had background mutation ("mutations are applied to random bytes of the grid"). The paper is an arXiv preprint (v2, 2 August 2024); no venue was checked. The critiques found are informal blog posts (Medium, Substack, Buttondown), and no peer-reviewed rebuttal was found [U, search].
- **Jokela.** The 100 % did not come from the 228M model: "The final model is 51.3 million parameters — about a quarter of the original 228M model that failed so completely". It was trained supervised on 200 generated examples, and the benchmark is "a sixteen-task benchmark spanning eight categories of Z80 optimization". The author is Alex Jokela; the page is dated 3 June 2026 [C, tinycomputers.io post opened directly].
- **"Weights computed, not trained" applies to the added layers.** Qwenputer: "The CPU is 11 transformer layers in front of Qwen's own, and none of their weights are learned: a compiler computes every one". The host model stays trained. nesformer puts "all 151 official opcodes" in the weights, while the PPU, controllers and NMI timing run in the host. Its exactness: "For the bundled test games, every frame also matches a conventional 6502 emulator's output exactly." Headline 6's "untrained" should be narrowed accordingly. The month "October 2026" was not re-checked; the READMEs give only 2026. "Three solid exceptions" is a Reading: one preprint, one journal paper, two self-reported hobby projects.
- **B model.** The 2926 proof obligations concern the model's own consistency (data types, system properties, well-definedness), not conformance to a chip. A later version reworked the model so that it could be animated in ProB [U, search].
- **Minor.** Dormann's decimal test is "Bruce Clark's code" (S10). tinyrv is MIT, and its README wording is "RV32GC and RV64GC compliance validated using riscof and riscv-tests". The `z80` wheels cover CPython 3.10–3.13. CHIP-8's 35 opcodes come from a table "based on the SUPER-CHIP specification from 1991 (but without the additional opcodes)", with footnoted differences from the 1978 set, so the count itself depends on the host.

**Upgrades from [U] to [C]:** the Hackaday article, opened. "Can Claude Write Z80 Assembly Code?" (19 April 2026): a hobbyist got a working Wordle on the TEC-1G by guiding the model step by step, and "Claude was overconfident and tossed out some nonexistent instructions". The model version appears only in a reader comment [U]. Also the Ubuntu 24.04 candidates (sdcc 4.2.0, cc65 2.19, gcc-riscv64-unknown-elf 13.2.0, qemu-user 8.2.2), and z88dk not packaged [C, apt-cache].

**Claim (6), no peer-reviewed work on models writing, translating or decompiling Z80/6502 code:** my own searches found none either (web, arXiv API for "Z80" and "6502", OpenAlex). It stays [U, search]. Nearby, but outside its scope: CompilerEval (2511.04132) covers x86, ARM and RISC-V only; one 2025 thesis identifies instruction sets from raw binaries with CNNs [U, title only]; and Z80-μLM, a tiny language model that runs on a Z80 [U, search].

**Omissions**
- **Two 2026 follow-ups use Z80 soups**, both with authors from Computational Life. Cicala, Niklasson, Randazzo … Agüera y Arcas, Richards, "Coevolution of self-replication and function in a digital primordial soup" (arXiv 2607.09211, July 2026): "random 32-byte Z80 assembly programs", where self-replication and polynomial evaluation coevolve. Jha … Agüera y Arcas … Niklasson, "Tapes Together Strong: The Co-evolution of Computation and Cooperation" (arXiv 2609.10817, September 2026): "a computational substrate of randomly initialized programs in Z80 machine code" [C, arXiv abstracts]. Reading: the Z80 is now the standing substrate of this line; this bears on placement options 1 and 3.
- **RISC-V proof routes besides Sail:** a Coq semantics ("Flexible Instruction-Set Semantics via Type Classes", arXiv 2104.00762) used with a verified compiler, and CakeML's RISC-V back end [U, search/memory]. They would show proofs running end to end from a high-level language to RV bytes.
- **Other candidates, options only** [U, memory]: the MSP430 (16-bit, small orthogonal set, GCC/LLVM), between the 8-bit machines and RV32I; WebAssembly, a small stack ISA with mechanised specifications and many compilers; the PDP-11, C's historical host.
- **Tools** [U, memory]: Compiler Explorer hosts cc65, llvm-mos and SDCC, for quick side-by-side lowering; cc65's sim65 runs compiled 6502 programs headless.

**Still open:** Zilog UM0080; whether Debian's SDCC 4.2.0 enables mos6502; whether the Ubuntu riscv64-unknown-elf package has RV32I multilib and C library support for plain RV32I; the licence of riscv-arch-test (Apache-2.0, not re-read); the Uxn opcode claims (not re-checked); the months for Qwenputer and nesformer; a venue for Computational Life; the ProB version of the B model.

**Blocked:** the GitHub API hit its rate limit mid-check (raw files and HTML pages used instead; riscv-arch-test metadata not re-read); the Semantic Scholar API returned 429; the Europe PMC full-text endpoint returned 503 (PLOS HTML used instead).
