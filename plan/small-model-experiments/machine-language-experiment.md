# Experiment design: does a small model build languages on a bare instruction set?

Design note, 2026-12-14. A plan for discussion, not a decision. Prior work and figures not yet checked are marked [U].

## The question

Give a small language model nothing but a bare instruction set and tasks to solve with it. Let it write solutions, keep the ones that work, and train on them. Does it build languages on top of the instructions: routines, then routines made of routines, a layered vocabulary with its own relations? If so, when and how: gradually, or in jumps where old solutions collapse into shorter ones?

Behind it, the working view being tested:
- A solution is a compiled algorithm: an instance of a set of concepts and their relations, that is, a language game, grown around solving something to an expected outcome.
- Every language game runs on a bottom line, here the instruction set.
- Learning is a round trip with floating units (the routines), minimising the cost of the units plus the cost of what they leave unexplained.
- Training compiles: what is written out step by step becomes automatic.
- Something linear (continuation: a model predicting the next token) gives rise to something multidimensional (a hierarchy of routines, a structure of concepts and relations).

## Why a plain model is not enough

A model trained only to continue code will almost certainly form internal features for recurring patterns (a loop, a swap): an implicit language, held in its weights. But it has nowhere to make a routine into a named unit that later solutions call; each solution is written out in full. Explicit languages need a mechanism for naming and keeping routines. The design adds one, and then compares the two: the explicit library and the implicit features.

## The bottom line: a toy machine

A small invented instruction set, not real hardware: a stack or register machine with roughly a dozen instructions (load, store, add, compare, jump, call, return, and a few more), a fixed memory, and an interpreter in a few hundred lines of Python.
- The bottom line is fully known and under control.
- Execution is cheap and exact, so every candidate solution can be checked.
- Real machine code is possible later; with it, most of the effort goes into the hardware's details rather than the question.

Open: stack or register machine; whether CALL exists from the start (a bare machine) or appears only through the library mechanism.

## Tasks and specifications

Tasks are given as input–output tests (the expected outcome, the requirements), generated in families of increasing difficulty: arithmetic (sum, maximum, multiply by repeated addition), list operations (reverse, count, filter, sort), string-like operations on number sequences, and composite tasks that reuse earlier ones. A curriculum, easy to hard, with held-out tasks for testing.

Caution: tests underdetermine the algorithm. On a much-used benchmark of real software issues, "29.6% [of] plausible patches induce different behavior than the ground truth patches" (arXiv 2503.15223, abstract, read in an earlier round). Passing the tests picks out a family of programs, not one. The design keeps several correct solutions per task and records how different they are.

## The loop

1. **Base model.** A small transformer (10–50 million parameters [U on the right size]) trained on randomly generated valid programs and their traces, so it learns the instruction set's grammar: the bottom line as a language.
2. **Wake.** For each task, the model samples candidate programs written with the current library. Each is run against the tests.
3. **Select.** Correct programs are kept, preferring short ones in terms of the current library (description length).
4. **Train.** The model is trained further on its own correct solutions (expert iteration, as in STaR [U]). Generating is training.
5. **Abstraction.** Periodically, recurring pieces of the kept solutions are extracted as new routines and added to the library, by a compression tool (Stitch) or by the model proposing them; old solutions are rewritten with the new routines.
6. Repeat.

Library as part of the instruction set (new opcodes) or as definitions given in the model's context: an open choice; the first is closer to "a new language", the second easier to build.

## What to measure

- **Library growth and depth:** how many routines, and how many layers (routines calling routines).
- **Reuse:** how often each routine is used across tasks, held-out tasks above all. The honest measure: model-built libraries are often barely reused; Berlot-Attwell, Rudzicz and Si (2024, arXiv 2410.20274) found "function reuse is extremely infrequent" in two such systems, with self-correction rather than reuse driving their gains.
- **Description length:** the total length of all solutions in terms of the current library, over time. A new routine that pays off should make it drop.
- **Suddenness:** whether the drops come in jumps, with old solutions collapsing into shorter ones (the Heaviside moment, the grokking switch), and whether hidden progress shows before them.
- **Shedding:** routines that fall out of use when better ones arrive.
- **Entropy:** how spread out the model's next-token predictions are, per task, as the library grows; whether a new routine lowers it along solutions.
- **Implicit against explicit:** probe the model's internal features (interpretability tools such as sparse autoencoders; `submissions/small-models-research.md`) and compare them with the explicit library: do the routines it names match patterns it already holds? The compiled-against-explained distinction, measured.
- **Variety of correct solutions:** how many distinct correct programs per task, and whether they converge as the library grows.

## Baselines

- The same loop without the abstraction step: does the model alone, by training on its own solutions, get as far?
- Abstraction by compression only, without retraining the model: the library-learning tools on their own.
- A hand-written library given at the start: how close does the learned one come, and does it look anything like it?

## Prior work to place it against

Checked in the research rounds of 2026-12-14 and 2026-12-19 (`submissions/programming-languages-practice-research.md`, `submissions/ai-binary-modification-research.md`, `submissions/simple-systems-research.md`): DreamCoder and its line (library learning: Stitch, babble, LILO), with the critique that model-built libraries are rarely reused (Berlot-Attwell and others on LEGO-Prover and TroVE); Voyager (a skill library grown by a model agent); AlphaDev (2023: assembly-level routines found by reinforcement learning); Meta's LLM Compiler (2024: models trained on compiler intermediate code and assembly); superoptimisers such as STOKE (2013: search for shorter equivalent machine code); "Computational Life" (Agüera y Arcas and others, arXiv 2024): self-replicators arising from random Z80 programs (not observed in SUBLEQ), with 2026 follow-ups on the same substrate (arXiv 2607.09211, 2609.10817). ReGAL is checked too (`submissions/programming-languages-practice-research.md`). Still [U]: CodeIt (2024: a self-improving program-synthesis loop on the ARC puzzles).

What looks new: starting from a bare instruction set with no human code, and asking whether a layered language emerges, when, and how it relates to what the model holds inside. Not yet checked against the literature as a whole; the simple-systems round found no peer-reviewed Z80- or 6502-trained models.

Jules's scope (2026-12-19): real but simple machines (Z80-class, with higher-level languages above) beside the invented toy machine.

## Scale and equipment

Small throughout. The toy machine and the tasks run on a laptop. The base model at 10–50 million parameters trains in hours to a day on one 24 GB GPU or on rented time; the loop adds sampling and execution, CPU-heavy but cheap. Rented GPU hours suffice for a first trial; one used 24 GB card (late-2026 second-hand prices around €1,250–1,550 [U]) for longer runs. [U on all timings until a first run.]

## Stages

1. The toy machine, the interpreter and the task generator; a hand-written library as a sanity check.
2. The base model on random programs; check it writes valid code.
3. The loop without abstraction (baseline 1).
4. The loop with compression-based abstraction.
5. The model proposing its own routines and their names.
6. Interpretability: implicit features against the explicit library.

## Risks

- Memorisation: the model learns the training tasks, not routines; held-out tasks guard against it.
- No reuse: the library grows but nothing builds on it; the measure shows it, and that is itself a finding.
- Reward hacking: programs that pass the tests by exploiting the generator; vary and check the tests.
- The bottom line too poor or too rich: too few instructions and nothing can be solved, too many and there is nothing to build.

## Open decisions (Jules)

- Stack or register machine; how bare the starting set is.
- Library as new instructions or as definitions in context.
- Which task families first.
- Run here (CPU stages), rented, or on own hardware.
- Whether a research round on the prior work still unchecked (above) comes first.
