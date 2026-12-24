---
layout: default
lastmod: 2026-05-27
title: "David Wheeler (1927–2004)"
description: "David Wheeler, British computer scientist: the first assembler, the invention of the subroutine, the Wheeler jump, and programming on the EDSAC."
summary: 'A Cambridge computer scientist on the EDSAC team who wrote the first assembler, the 31-instruction initial orders of 1949, and invented the subroutine and the Wheeler jump. Co-author of the first textbook on programming (1951).'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Wheeler (David)

# David Wheeler (1927–2004)

David Wheeler, the Cambridge computer scientist who wrote the first assembler, was born on 9 February 1927 in Birmingham, England. He was an undergraduate at Trinity College, Cambridge (BA in mathematics, 1948), and did his PhD at Cambridge (1951) — one of the first PhDs in computer science awarded anywhere, with a thesis on programming techniques for the [EDSAC](https://en.wikipedia.org/wiki/EDSAC).

Wheeler was a member of the team that built and programmed the EDSAC under [Maurice Wilkes](https://en.wikipedia.org/wiki/Maurice_Wilkes) — one of the first practical stored-programme computers. The EDSAC ran its first programme on 6 May 1949; Wheeler's initial orders (the bootstrap assembler) were among the first programmes it executed. The programming environment was minimal: there was no operating system, no high-level language, no editor. Programmes were entered on paper tape in binary or in the mnemonic code that Wheeler's assembler translated.

He did postdoctoral work at the University of Illinois (1951–53), working on the ILLIAC I computer. He returned to Cambridge, where he was a fellow of Darwin College and professor of computer science. Apart from the two years at Illinois, Wheeler spent his career at Cambridge, contributing to compiler design, operating systems, security, and the design of the Cambridge computing service. The saying "All problems in computer science can be solved by another level of indirection" is widely attributed to Wheeler (sometimes with the addition "...except for the problem of too many levels of indirection").

He was made a Fellow of the Royal Society (1981). He died on 13 December 2004 in Cambridge.

---

## The assembler and the subroutine

**The initial orders.** The EDSAC's initial orders — Wheeler's 31-instruction bootstrap — were the first assembler: a programme that reads a sequence of mnemonics (short alphabetic codes representing machine instructions) and translates them into the binary patterns the machine executes. Before the initial orders, programming the EDSAC required entering binary codes directly. After them, programmers could write in a notation that was still close to the machine but readable by humans. The step is small in hindsight and was revolutionary in practice: it created the first layer of abstraction in programming, and the principle — that programmes can be written in languages that are then translated into machine code — is the foundation of all subsequent programming-language development. Loaded into the machine in binary, the bootstrap was, in a precise sense, the first software tool.

**The subroutine and the Wheeler jump.** Wheeler invented the subroutine. A subroutine is a closed, reusable block of code that performs a specific task, can be called from any point in a programme, and returns control to the caller when finished. The concept requires a mechanism for storing the return address (the point in the calling programme to which control should return) and for jumping to that address when the subroutine completes. Wheeler invented this mechanism — the Wheeler jump — for the EDSAC. The subroutine made it possible to write modular programmes: a library of subroutines for common tasks (input/output, arithmetic, mathematical functions) could be maintained and reused across programmes. [Wilkes, Wheeler, and Stanley Gill](#wilkes-1951) published *The Preparation of Programs for an Electronic Digital Computer* (1951), the first textbook on programming, which documented the subroutine library approach. Wheeler described the subroutine mechanism in "[The use of sub-routines in programmes](#wheeler-1952)" (1952).

---

## References

- <span id="wheeler-1952"></span>**Wheeler, David J.** (1952). [The use of sub-routines in programmes](https://doi.org/10.1145/609784.609816). In *Proceedings of the 1952 ACM National Meeting (Pittsburgh)*, 235–236.
- <span id="wilkes-1951"></span>**[Wilkes, Maurice V.](https://en.wikipedia.org/wiki/Maurice_Wilkes)**, David J. Wheeler and [Stanley Gill](https://en.wikipedia.org/wiki/Stanley_Gill) (1951). *The Preparation of Programs for an Electronic Digital Computer*. Cambridge, MA: Addison-Wesley.
