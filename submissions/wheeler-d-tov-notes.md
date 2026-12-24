# David Wheeler: checked material for the rework

2026-12-24. **REWRITE**: two "firsts" are disputed, the assembler's history is wrong, and the work after 1951 is missing.

Sources: **IEEE** = [profile](https://www.computer.org/profiles/david-wheeler) (Computer Pioneer Award); **CHM** = [Computer History Museum](https://computerhistory.org/profile/david-john-wheeler/); **MR** = Martin Richards, Cambridge, [the initial orders](https://www.cl.cam.ac.uk/~mr10/edsacposter.pdf), order by order; **Lab** = [history of the Computer Laboratory](https://www.cl.cam.ac.uk/relics/history.html); **W** = Wikipedia. Wheeler's papers by abstract; the book of 1951 not open.

## Life

Born in Birmingham on 9 February 1927. Mathematics at Trinity College, Cambridge, 1945–48; joined Maurice Wilkes's group around the EDSAC as a student in 1947. Doctorate 1951, the first the laboratory gave (IEEE). Assistant professor at Illinois 1951–53, for the ORDVAC and ILLIAC (IEEE), **not "postdoctoral"**. Then Cambridge; professor of computer science 1977, retired 1994. Fellow of the Royal Society 1981 (IEEE, W; CHM has 1983). Died in Cambridge on 13 December 2004.

## Main ideas

- **The initial orders, the first assembler** (1949) — *used by the post of 11 April 2026*. Held; correct the story. A computer obeys only numbers in binary. On the EDSAC a programmer punched one letter for the operation and an ordinary decimal number for the place in the store. Wheeler's program, 31 orders long, read this and turned it into binary. It sat on switches and was put into the store at every start (MR). The Computer Society credits him with the first *assembly language*.
- **The subroutine** (1949–52) — *field*. Held. A piece of program that does one task, such as a square root, and can be used in other programs. He describes it as "a self-contained part of a programme, which is capable of being used in different programmes" ([1952](https://doi.org/10.1145/609784.609816), abstract).
- **The Wheeler jump** — *field*. Held; how it works is missing. The EDSAC could not remember from where it had jumped. So the calling program leaves its own address, and the subroutine first writes from it the order that will lead back, at its own end (W, *Wheeler jump*).
- **The library** (1950, 1951) — *field*. Held. The orders could be changed while being read in, so that a ready-made piece fits anywhere ([1950](https://doi.org/10.1098/rspa.1950.0121), abstract). By 1951 there were 87 (W, *EDSAC*).
- **The first book on programming** (1951, with Wilkes and Stanley Gill) — *field*. Held; so the Lab.
- **Another level of indirection** — *field*. Held. "All problems in computer science can be solved by another level of indirection": do not reach a thing directly, but by way of something that points to it. Attributed to him by Butler Lampson; the saying went on "But that usually will create another problem" ([Diomidis Spinellis](https://www.spinellis.gr/pubs/inbook/beautiful_code/html/Spi07g.html), 2007). The page's ending is another version (W).
- **The Burrows–Wheeler transform** (1994, with Michael Burrows) — *field*. **NOT HELD**, and today his most used work. It reorders a text so that like letters come to stand together, and can be undone. The text can then be packed smaller. Used in bzip2 (W: found in 1983).
- **The Tiny Encryption Algorithm** (1995, with Roger Needham) — *field*. **NOT HELD.** A cipher of a few lines.

## Firm words

- **"Wheeler invented the subroutine"**: the idea is older. Alan Turing (1945) and John Mauchly (1947) had described it, and Goldstine and von Neumann in 1948 (W, *Subroutine*). What he is credited with is the *closed* subroutine with its way back, in daily use (CHM).
- **"The first assembler"**: Kathleen Booth and Andrew Booth wrote a notation of this kind for a machine in London in 1947 (W, *Assembly language*). Say: *often called the first*.
- **"Before the initial orders, programming the EDSAC required entering binary codes directly"**: wrong. The machine started with them; the first program, 6 May 1949, was read in by them (MR).
- **"Loaded in binary … the first software tool"**, "revolutionary", "the foundation of all subsequent": cut.
- "One of the first PhDs in computer science awarded anywhere": W says the first; use IEEE.
- "Compiler design, operating systems": not found. Found: EDSAC 2, Titan, the CAP computer, the Cambridge Ring (a network), compression, security (CHM).

## References

Keep both. Add:

- <span id="burrows-1994"></span>**Burrows, Michael** and David J. Wheeler (1994). *A Block-Sorting Lossless Data Compression Algorithm*. Research Report 124. Palo Alto, CA: Digital Equipment Corporation, Systems Research Center.
- <span id="spinellis-2007"></span>**Spinellis, Diomidis** (2007). [Another level of indirection](https://www.spinellis.gr/pubs/inbook/beautiful_code/html/Spi07g.html). In Andy Oram and Greg Wilson (eds), *Beautiful Code*. Sebastopol, CA: O'Reilly.
- <span id="wheeler-1950"></span>**Wheeler, David J.** (1950). [Programme organization and initial orders for the EDSAC](https://doi.org/10.1098/rspa.1950.0121). *Proceedings of the Royal Society A* 202(1071): 573–589.
- <span id="wheeler-1995"></span>**Wheeler, David J.** and Roger M. Needham (1995). [TEA, a tiny encryption algorithm](https://doi.org/10.1007/3-540-60590-8_29). In *Fast Software Encryption*, 363–366. Berlin: Springer.

## Linking pages

- **Post of 11 April 2026** (Jules's text): 31 instructions and "the first assembler" agree with IEEE. "Written by hand in binary" not found; the orders were wired on switches.
