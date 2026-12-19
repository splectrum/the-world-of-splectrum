# Language games across the stack

Captured 2026-12-19, from the discussion of AI working on compiled binaries (`submissions/ai-binary-modification-research.md`, with its cold check).

Marks: **[A]** Jules's position, verbatim or near-verbatim; **[S]** Claude's observation or suggestion, to be confirmed; **[U]** unverified, to go through a research round before it backs anything.

## 1. The question

- [A] "In order to be able to do these operations on binaries there needs to be enough understanding across the language stack to be able to do that. There are concepts that are rewritten (higher level language compiling) in lower languages. So how do those language games translate?"

## 2. The stack as formalised language games

- [S] Each layer is a language game of its own: source (loops, types, ownership, names), intermediate representation (values and data flow), assembly (registers, jumps, calling conventions), machine code (bytes). Each is formalised, so within it a word's use is locked to one flavour (the glossary's wording: settled in practice, formalised into a locked concept flavour).
- [S] That is why a compiler can translate where Benjamin's *Brot* and *pain* cannot be swapped: meaning has been narrowed to behaviour, and compilation guarantees only that behaviour is preserved. Intent, names and the reason for a construct are dropped.

## 3. How a concept crosses the stack

- [S] **Erased, surviving as behaviour:** ordinary compilation. A loop over a list becomes a counter, a compare and a jump, or vector instructions; the concept is gone, a pattern doing the same work remains.
- [S] **Carried down as a contract:** Rattle, and Anthropic's binary-level proofs (22 October 2026). The concept is stated at the top as what a function requires and guarantees, and must be proved again of the lower layer. It travels as an obligation, not as a word.
- [S] **Recovered from patterns:** decompilation by models. A run of instructions is recognised as a loop over an array; names and types are guessed back. Meaning read off context, as in the Bradley–Terilla line's concepts read off word-and-context tables; statistical, so outputs that pass every test can still behave differently (5.4% on average in one 2026 study, 8–33% in another; research note and its cold check).
- [S] **Learned inside the lower game:** models editing the bits of executables with no source and no disassembly (Chacón Sartori, arXiv 2611.35246, abstract level in the cold check). No higher layer to translate from. Open: what such a model holds as "concepts" in the binary game, and how they compare with source-level ones.
- [S] SuperCoder (2025–26): models do better improving code within one game (assembly from -O3 assembly) than translating across games (C to assembly). The authors: LLMs "cannot replace compilers themselves", "at least in their current state" (cold check).

## 4. A conjecture to test

- [S, U] Abstract interpretation (Cousot and Cousot) relates a concrete semantics to an abstract one by a Galois connection. Formal concept analysis rests on a Galois connection between objects and attributes, and the nucleus of a profunctor is its enriched form (`/positioning/subjects/c/ct/enriched-category-theory/`). If the stack's layers are related by such round trips, the concepts that survive compiling and decompiling would be something like the fixed points of the round trip. Not found stated by anyone yet.

## 5. Meets

- The vocabulary division (language games as concept sets, a vocabulary spanning many games): the stack as one vocabulary, its layers as games.
- `submissions/the-nowhere-context.md`: behaviour as the context promoted to "what counts" in compilation.
- `submissions/programming-languages-practice-research.md`, `plan/small-model-experiments/machine-language-experiment.md`, `submissions/new-ideas-need-new-languages.md`.
- The Benjamin post (*Brot* and *pain*): translation that works by narrowing meaning.

## 6. For the research round

1. Chacón Sartori (2611.35246) in full: what is edited, how tasks are specified and checked, what the authors say the model understands.
2. Whether abstract interpretation's Galois connections have been tied to formal concept analysis or to concept recovery in decompilation; whether anyone states the fixed-point reading.
3. Who treats compilation or decompilation as translation between languages, or uses language-game or translation-theory terms for it (compiler theory, philosophy of computing, e.g. Gastaldi's HaPoC circle).
4. What is known about what models represent internally when working on assembly or binaries (interpretability of code models at low level; learned correspondences between source and assembly).
5. Idiom recovery in decompilation: how loops, types and names are recognised, statistically and by rule.
