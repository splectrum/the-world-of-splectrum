---
layout: default
lastmod: 2026-12-24
title: "David Wheeler (1927–2004)"
description: "David Wheeler, British computer scientist: the initial orders of the EDSAC, the subroutine and the Wheeler jump, compression and encryption."
summary: 'David Wheeler was a Cambridge computer scientist who wrote the *initial orders* of the EDSAC computer (1949), often called the first assembler, and devised the *Wheeler jump*, the way a *subroutine* finds its way back. Later he was co-author of a method of data compression, the *Burrows–Wheeler transform*.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Wheeler (David)

# David Wheeler (1927–2004)

{% include person-summary.html %}

[Wheeler](https://en.wikipedia.org/wiki/David_Wheeler_(computer_scientist)) was born in Birmingham in 1927, studied mathematics at Cambridge and joined [Maurice Wilkes](https://en.wikipedia.org/wiki/Maurice_Wilkes)'s group, which was building the EDSAC computer, in 1947. After his doctorate in 1951 he spent two years at the University of Illinois, then returned to Cambridge, where he became professor of computer science. He was elected to the Royal Society and died in 2004 ([IEEE Computer Society](#ieee-wheeler); [Computer History Museum](#chm-wheeler)).

---

## Programming the EDSAC

**The initial orders** are the small program the machine started with. A programmer wrote one letter for each operation and an ordinary number for the place in the store; Wheeler's 31 orders, or instructions, read this and turned it into the binary the machine obeys ([Martin Richards](#richards-edsac)). They are often called the first *assembler* ([IEEE Computer Society](#ieee-wheeler); [Wikipedia](https://en.wikipedia.org/wiki/EDSAC)).

**The subroutine** is a piece of program that does one task, such as taking a square root, and can be used in different programs ([1952](#wheeler-1952)). The idea was older: [Alan Turing](/positioning/persons/t/turing/) had discussed it in 1945 ([Wikipedia](https://en.wikipedia.org/wiki/Function_(computer_programming))). Wheeler is generally credited as the first to define it formally and use it ([Computer History Museum](#chm-wheeler)).

**The Wheeler jump** is the way a subroutine finds its way back to the program that called it. The EDSAC could not remember from where it had jumped. So the calling program left its own address, and the subroutine wrote from it, at its own end, the order that would lead back ([Wikipedia](https://en.wikipedia.org/wiki/Wheeler_jump)).

**The library** was a stock of ready-made subroutines. A second version of the initial orders, later in 1949, could change a piece of program while reading it in, so that it fitted anywhere in the store ([1950](#wheeler-1950); [Mark Smotherman](#smotherman-edsac)).

**The first book on programming**, as it is often called, by Wilkes, Wheeler and Stanley Gill, set out the method and the library ([1951](#wilkes-1951); [IEEE Computer Society](#ieee-wheeler)).

---

## Later work

**Another level of indirection.** "All problems in computer science can be solved by another level of indirection": do not reach a thing directly, but by way of something that points to it. The saying is attributed to him, with the addition that this will usually create another problem ([Diomidis Spinellis](#spinellis-2007)).

**The Burrows–Wheeler transform**, with Michael Burrows, reorders a text so that like letters tend to stand together, and can be undone. The text can then be packed smaller ([1994](#burrows-1994)); the compression program [bzip2](https://en.wikipedia.org/wiki/Bzip2) uses it.

**The Tiny Encryption Algorithm**, with Roger Needham, is a cipher that takes only a few lines of program ([1995](#wheeler-1995)).

**Machines and networks.** He also worked on later Cambridge computers, on a local network, the *Cambridge Ring*, and on security ([Computer History Museum](#chm-wheeler); [IEEE Computer Society](#ieee-wheeler)).

---

## References

- <span id="burrows-1994"></span>**Burrows, Michael** and David J. Wheeler (1994). *A Block-Sorting Lossless Data Compression Algorithm*. Research Report 124. Palo Alto, CA: Digital Equipment Corporation, Systems Research Center.
- <span id="chm-wheeler"></span>**Computer History Museum** (n.d.). [David John Wheeler](https://computerhistory.org/profile/david-john-wheeler/).
- <span id="ieee-wheeler"></span>**IEEE Computer Society** (n.d.). [David Wheeler](https://www.computer.org/profiles/david-wheeler). Computer Pioneer Award profile.
- <span id="richards-edsac"></span>**Richards, Martin** (n.d.). [EDSAC initial orders and squares program](https://www.cl.cam.ac.uk/~mr10/edsacposter.pdf). University of Cambridge.
- <span id="smotherman-edsac"></span>**Smotherman, Mark** (n.d.). [EDSAC](https://people.computing.clemson.edu/~mark/edsac.html). Clemson University.
- <span id="spinellis-2007"></span>**Spinellis, Diomidis** (2007). [Another level of indirection](https://www.spinellis.gr/pubs/inbook/beautiful_code/html/Spi07g.html). In Andy Oram and Greg Wilson (eds), *Beautiful Code*. Sebastopol, CA: O'Reilly.
- <span id="wheeler-1950"></span>**Wheeler, David J.** (1950). [Programme organization and initial orders for the EDSAC](https://doi.org/10.1098/rspa.1950.0121). *Proceedings of the Royal Society A* 202(1071): 573–589.
- <span id="wheeler-1952"></span>**Wheeler, David J.** (1952). [The use of sub-routines in programmes](https://doi.org/10.1145/609784.609816). In *Proceedings of the 1952 ACM National Meeting (Pittsburgh)*, 235–236.
- <span id="wheeler-1995"></span>**Wheeler, David J.** and Roger M. Needham (1995). [TEA, a tiny encryption algorithm](https://doi.org/10.1007/3-540-60590-8_29). In *Fast Software Encryption*, 363–366. Berlin: Springer.
- <span id="wilkes-1951"></span>**[Wilkes, Maurice V.](https://en.wikipedia.org/wiki/Maurice_Wilkes)**, David J. Wheeler and [Stanley Gill](https://en.wikipedia.org/wiki/Stanley_Gill) (1951). *The Preparation of Programs for an Electronic Digital Computer*. Cambridge, MA: Addison-Wesley.
