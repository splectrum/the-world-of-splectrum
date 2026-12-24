# Linus Torvalds — checked material for the rework

2026-12-24. **REWRITE**: no references at all, everything told twice, and his ideas (openness, trust, the design of Git) missing. Checked at the source named: **H** = his own [history of Linux](https://www.cs.cmu.edu/~awb/linux.history.html), 1992; **N1**, **N12** = release notes 0.01 and 0.12; **T** = talk at Google, 2007; **KP** = kernel documentation; **I** = [IEEE Computer Society profile](https://www.computer.org/profiles/linus-torvalds); **CW** = *Computerworld*, 2005; **W** = Wikipedia.

## Life

Born Helsinki, 28 December 1969; University of Helsinki from 1988, master's in computer science, with a thesis on Linux (I). To California in 1997 for the chip maker Transmeta; from 2003 full time on the kernel, for what became the Linux Foundation (I, W). One award is enough: Millennium Technology Prize, 2012 (W). Leave out Subsurface.

## Main ideas

- **The Linux kernel** (1991) — *used by git*. Held. The kernel is the part of an operating system that shares out the machine among the programs. As a student he wanted to learn what his new 386 computer could do, and wanted something better than Minix, Andrew Tanenbaum's small Unix for teaching. On 25 August 1991 he announced it: "just a hobby, won't be big and professional like gnu" (H).
- **Free to all** — *field*. Held, reason wrong. The first licence forbade taking money. From 1 February 1992 he put it under the GNU licence, because users asked for this (N12).
- **With the GNU tools a whole system** — *field*. Held. "Sadly, a kernel by itself gets you nowhere" (N1): most of the tools used with it were GNU's.
- **Release often, let others look** — *field*. **Not held.** He put out versions constantly and treated users as fellow developers. Eric Raymond (*The Cathedral and the Bazaar*) drew from this "given enough eyeballs, all bugs are shallow", and called it *Linus's Law*. The words are Raymond's.
- **One person decides, through a chain of trust** — *used by the-distributed-model*. **Half held.** Only he can take changes into the official kernel. He picks few himself (112 of 9,500 in one release): those who look after a part send him what they have accepted, and they trust others in turn (KP). "I only need to trust 5, 10, 15 people" (T).
- **Git** (2005) — *used by git, the-distributed-model*. Held. BitKeeper's owner withdrew the free licence after Andrew Tridgell had written a tool that read its data (CW). No other system would do: he wanted one that was distributed, fast, and gave back exactly what was put in (T).
- **Everyone has a copy** — *used by the-distributed-model*. **Not held.** With one central store somebody must decide who may write to it, and people quarrel. If everyone has the whole, "it's your copy". Asked whether the politics had only been moved, he agreed: somebody must still merge; but this rests on trust (T).
- **Names made from content** — *used by the-object-model*. **Not held.** Each stored thing is named by a number worked out from its content, so any damage shows. This was meant against accidents, not attackers (T).

## Firm words

- **Wrote Git in days**: he says "two weeks" (T). Begun 3 April 2005; storing its own code by 7 April; to Junio Hamano on 26 July (W, which cites the mails).
- **Distributed version control is not his idea**: he credits BitKeeper (T).
- **"One of the most widely deployed"**: give an example: Android's kernel is built on Linux ([Android documentation](https://source.android.com/docs/core/architecture/kernel)).

## Critics

- **"LINUX is obsolete"** (Tanenbaum, 29 January 1992): **not held; the known debate.** The whole system in one block is "a giant step back into the 1970s"; small separate parts, a *microkernel*, are better; and it is tied to one chip. Torvalds granted that microkernels are nicer in theory, and defended Linux as made for that chip and free (W).
- **His tone.** In September 2018 he apologised for having hurt people and perhaps driven them away, and took time off (*ZDNET*); back in October (W). One sentence.

## References to add

- <span id="kernel-process"></span>, <span id="mcmillan-2005"></span>, <span id="torvalds-2007"></span>: as on the Git pages (own name unlinked).
- <span id="raymond-2000"></span>**[Raymond, Eric S.](https://en.wikipedia.org/wiki/Eric_S._Raymond)** (2000). [*The Cathedral and the Bazaar*](http://www.catb.org/~esr/writings/cathedral-bazaar/cathedral-bazaar/ar01s04.html). Version 3.0.
- <span id="tanenbaum-1992"></span>**[Tanenbaum, Andrew S.](https://en.wikipedia.org/wiki/Andrew_S._Tanenbaum)** (1992). [LINUX is obsolete](https://groups.google.com/g/comp.os.minix/c/wlhw16QWltI). *comp.os.minix*, 29 January 1992.
- <span id="torvalds-1991"></span>**Torvalds, Linus** (1991). [Notes for Linux release 0.01](https://www.kernel.org/pub/linux/kernel/Historic/old-versions/RELNOTES-0.01).
- <span id="torvalds-1992"></span>**Torvalds, Linus** (1992). [Linux's history](https://www.cs.cmu.edu/~awb/linux.history.html). 31 July 1992. With his announcement of 25 August 1991.
- <span id="torvalds-1992b"></span>**Torvalds, Linus** (1992). [Release notes for Linux 0.12](https://www.kernel.org/pub/linux/kernel/Historic/old-versions/RELNOTES-0.12).
- <span id="vaughan-nichols-2018"></span>**Vaughan-Nichols, Steven** (2018). [Linus Torvalds takes a break from Linux](https://www.zdnet.com/article/linus-torvalds-takes-a-break-from-linux/). *ZDNET*, 16 September 2018.

## Linking pages

- **git/index**: "reverse-engineered" is the charge of McVoy and Torvalds; Tridgell confirmed only a tool that worked with BitKeeper (CW). The dates have no source.
- **the-object-model**: "in Torvalds' account" is right; source `torvalds-2007`.
- **the-distributed-model**: no error.
