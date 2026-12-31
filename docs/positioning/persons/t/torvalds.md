---
layout: default
lastmod: 2026-12-24
title: "Linus Torvalds (1969–)"
description: "Linus Torvalds, Finnish-American software engineer: the Linux kernel, free licensing, a chain of trust, and the design of Git."
summary: "Linus Torvalds is a Finnish-American software engineer who began the Linux kernel and wrote Git, with which programmers keep track of changes."
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Torvalds

# Linus Torvalds (1969–)

{% include person-summary.html %}

[Torvalds](https://en.wikipedia.org/wiki/Linus_Torvalds) was born in Helsinki in 1969, took a master's degree in computer science at the university there, and went to work in California in 1997. From 2003 he worked full time on the kernel ([IEEE Computer Society](#ieee-torvalds)).

---

## Linux

**The Linux kernel.** A *kernel* is the part of an operating system that shares out the machine among the programs. As a student Torvalds wanted to learn what his new computer could do, and wanted something better than Minix, a small teaching system. In August 1991 he announced his work as "just a hobby, won't be big and professional like gnu" (reprinted in [1992a](#torvalds-1992)). A kernel alone gets you nowhere, he noted: with the tools of the GNU project, which was building a free system but had no kernel yet, it made a whole system ([1991](#torvalds-1991)). Android's kernel, among others, is now built on Linux ([Android documentation](#android-doc)).

**Free licensing.** At first his licence forbade taking money. From 1992 he put the kernel under the GNU General Public License, because users asked ([0.12 notes](#torvalds-1992b)). That [licence](#fsf-1991) lets anyone use, change and pass on the program, and what is passed on stays under the same terms.

**Release often.** He put out new versions constantly and treated users as fellow developers, as [Eric Raymond](#raymond-2000) tells it. Raymond drew from this the rule that "given enough eyeballs, all bugs are shallow", and named it *Linus's Law*.

**A chain of trust.** Only he takes changes into the official kernel. Those who look after its parts send him what they have accepted, and they trust others in turn ([kernel documentation](#kernel-process)). "I only need to trust 5, 10, 15 people," he said ([2007](#torvalds-2007)).

---

## Git

**[Git](/positioning/subjects/g/git/)** keeps the history of a project's files. He wrote it in 2005, after the kernel lost its free licence for BitKeeper, the system it had used ([Robert McMillan](#mcmillan-2005)). He wanted it distributed, fast, and giving back exactly what was put in ([2007](#torvalds-2007)). Within months he handed it to Junio Hamano ([2005](#torvalds-2005)).

**Distributed version control.** Everyone has a full copy of the history. With one central store, he argued, somebody must decide who may write to it, and people quarrel; with your own copy you may change what you like ([2007](#torvalds-2007)). More is told under [Git as a distributed system](/positioning/subjects/g/git/the-distributed-model/).

**Names made from content.** Each thing Git stores is named by a number worked out from its content (a *hash*), so that damage shows. He meant this against accidents more than attackers ([2007](#torvalds-2007)).

---

## Criticism

**One large kernel or many small parts.** A system whose core is one large block is "a giant step back into the 1970s", [Andrew Tanenbaum](#tanenbaum-1992) wrote in 1992: it should be many small parts (a *microkernel*). Torvalds granted that this is nicer in theory and defended Linux as made for the machine it ran on, and free ([1992](#tanenbaum-1992)).

---

## References

- <span id="android-doc"></span>**Android Open Source Project** (n.d.). [Kernel overview](https://source.android.com/docs/core/architecture/kernel).
- <span id="fsf-1991"></span>**Free Software Foundation** (1991). [GNU General Public License, version 2](https://spdx.org/licenses/GPL-2.0-only.html).
- <span id="ieee-torvalds"></span>**IEEE Computer Society** (n.d.). [Linus Torvalds](https://www.computer.org/profiles/linus-torvalds).
- <span id="kernel-process"></span>**Linux kernel project** (n.d.). [How the development process works](https://docs.kernel.org/process/2.Process.html). The Linux Kernel documentation.
- <span id="mcmillan-2005"></span>**McMillan, Robert** (2005). [After controversy, Torvalds begins work on "git"](https://www.computerworld.com/article/1457456/after-controversy-torvalds-begins-work-on-git.html). *Computerworld*, 20 April 2005.
- <span id="raymond-2000"></span>**[Raymond, Eric S.](https://en.wikipedia.org/wiki/Eric_S._Raymond)** (2000). [*The Cathedral and the Bazaar*](http://www.catb.org/~esr/writings/cathedral-bazaar/cathedral-bazaar/ar01s04.html). Version 3.0.
- <span id="tanenbaum-1992"></span>**[Tanenbaum, Andrew S.](https://en.wikipedia.org/wiki/Andrew_S._Tanenbaum)** (1992). [LINUX is obsolete](https://groups.google.com/g/comp.os.minix/c/wlhw16QWltI). *comp.os.minix*, 29 January 1992.
- <span id="torvalds-1991"></span>**Torvalds, Linus** (1991). [Notes for Linux release 0.01](https://www.kernel.org/pub/linux/kernel/Historic/old-versions/RELNOTES-0.01).
- <span id="torvalds-1992"></span>**Torvalds, Linus** (1992a). [Linux's history](https://www.cs.cmu.edu/~awb/linux.history.html). 31 July 1992.
- <span id="torvalds-1992b"></span>**Torvalds, Linus** (1992b). [Release notes for Linux 0.12](https://www.kernel.org/pub/linux/kernel/Historic/old-versions/RELNOTES-0.12).
- <span id="torvalds-2005"></span>**Torvalds, Linus** (2005). [Meet the new maintainer..](https://lore.kernel.org/git/Pine.LNX.4.58.0507262004320.3227@g5.osdl.org/). Git mailing list, 27 July 2005.
- <span id="torvalds-2007"></span>**Torvalds, Linus** (2007). [Talk on Git at Google](https://archive.kernel.org/oldwiki/git.wiki.kernel.org/index.php/LinusTalk200705Transcript.html), May 2007. Transcript.
